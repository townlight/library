"""The SQLite publication behaviors, run against the PostgreSQL backend.

These cases copy the save, edit, approve, link and history behaviors from
``tests/test_publication.py``; that file is not modified.  They need a
disposable PostgreSQL database whose tables were migrated with
``townlight_core.migrations.runner.upgrade_to_head``.  Set
``TOWNLIGHT_LIBRARY_TEST_PG_URL`` to that database, or they skip.
"""

import json
import os

import pytest
import sqlalchemy as sa

from civiclibrary.publication import (
    Conflict,
    InvalidInput,
    LibraryPrincipal,
    NotFound,
    Unauthorized,
)
from civiclibrary.publication_pg import (
    LibraryPublicationPgRepository,
    ensure_library_schema,
)

PG_URL = os.environ.get("TOWNLIGHT_LIBRARY_TEST_PG_URL")

pytestmark = pytest.mark.skipif(
    not PG_URL,
    reason="TOWNLIGHT_LIBRARY_TEST_PG_URL is not set; PostgreSQL tests need a disposable "
    "database migrated with upgrade_to_head()",
)

SECRET = "PRIVATE-NOTE-DO-NOT-EXPORT"

_TABLES = (
    "townlight_core_handoff_receipts",
    "townlight_core_handoffs",
    "townlight_core_source_links",
    "library_source_link_receipts",
    "townlight_core_source_approvals",
    "townlight_core_source_revisions",
    "townlight_core_source_items",
)


@pytest.fixture(scope="session", autouse=True)
def _schema():
    if not PG_URL:
        return
    engine = sa.create_engine(PG_URL)
    try:
        with engine.connect() as connection:
            present = connection.execute(
                sa.text("SELECT to_regclass('townlight_core_source_revisions')")
            ).scalar()
        if present is None:
            from townlight_core.migrations.runner import upgrade_to_head

            os.environ["DATABASE_URL"] = PG_URL
            upgrade_to_head()
        ensure_library_schema(engine)
    finally:
        engine.dispose()


@pytest.fixture()
def engine():
    created = sa.create_engine(PG_URL)
    with created.begin() as connection:
        connection.execute(sa.text(f"TRUNCATE {', '.join(_TABLES)}"))
    try:
        yield created
    finally:
        created.dispose()


@pytest.fixture()
def repo(engine):
    return LibraryPublicationPgRepository(engine)


def principal(actor_id="staff-1", display_name="Staff One", roles=("library-staff",)):
    return LibraryPrincipal(actor_id, display_name, frozenset(roles))


STAFF = principal()
APPROVER = principal("approver-1", "Approver One", ("library-approver", "library-staff"))
OUTSIDER = principal("patron-1", "Patron One", ("patron",))


def create_item(repo, who=STAFF, **overrides):
    fields = {
        "title": "Fictional Story Hour",
        "starts_at": "2026-05-01T10:00:00-05:00",
        "location": "Fictional Main Hall",
        "description": "A fictional program for testing.",
        "private_notes": SECRET,
    }
    fields.update(overrides)
    return repo.create(who, **fields)


def approve_current(repo, item, who=APPROVER):
    return repo.approve(who, item["id"], item["revision"], item["sha256"])


def test_durable_create_edit_list_and_reopen(repo):
    created = create_item(repo)
    assert created["revision"] == 1
    assert created["private_notes"] == SECRET
    assert "+00:00" in created["content"]["starts_at"]

    reopened = LibraryPublicationPgRepository(repo.engine)
    loaded = reopened.get(STAFF, created["id"])
    assert loaded["sha256"] == created["sha256"]
    assert [item["id"] for item in reopened.list_items(STAFF)] == [created["id"]]

    edited = reopened.edit(STAFF, created["id"], 1, title="Fictional New Title")
    assert edited["revision"] == 2
    assert edited["sha256"] != created["sha256"]
    assert edited["content"]["title"] == "Fictional New Title"
    assert reopened.get(STAFF, created["id"], 1)["content"]["title"] == "Fictional Story Hour"


def test_nonstaff_denied_every_api(repo):
    item = create_item(repo)
    calls = [
        lambda: repo.create(OUTSIDER, title="x"),
        lambda: repo.list_items(OUTSIDER),
        lambda: repo.get(OUTSIDER, item["id"]),
        lambda: repo.edit(OUTSIDER, item["id"], 1, title="x"),
        lambda: repo.approve(OUTSIDER, item["id"], 1, item["sha256"]),
        lambda: repo.public_snapshot(OUTSIDER, item["id"]),
        lambda: repo.link_receipts(OUTSIDER, item["id"], 1, "article-1", 1),
    ]
    for call in calls:
        with pytest.raises(Unauthorized):
            call()


def test_only_approver_roles_may_approve(repo):
    item = create_item(repo)
    with pytest.raises(Unauthorized):
        repo.approve(STAFF, item["id"], 1, item["sha256"])
    assert approve_current(repo, item)["approval"]["actor_id"] == "approver-1"


def test_public_snapshot_requires_approval_and_excludes_private_notes(repo):
    item = create_item(repo)
    with pytest.raises(NotFound):
        repo.public_snapshot(STAFF, item["id"])
    approved = approve_current(repo, item)
    snapshot = repo.public_snapshot(STAFF, item["id"])
    assert snapshot["approval"]["sha256"] == approved["sha256"]
    assert snapshot["revision"] == 1
    assert SECRET not in json.dumps(snapshot)
    assert set(snapshot["content"]) == {
        "id",
        "revision",
        "title",
        "starts_at",
        "location",
        "description",
    }
    assert set(snapshot) == {"id", "revision", "title", "sha256", "content", "approval", "links"}


def test_approval_rejects_stale_revision_and_hash(repo):
    item = create_item(repo)
    with pytest.raises(Conflict):
        repo.approve(APPROVER, item["id"], 2, item["sha256"])
    with pytest.raises(Conflict):
        repo.approve(APPROVER, item["id"], 1, "0" * 64)
    approve_current(repo, item)


def test_edits_preserve_approved_v1_and_invalidate_current(repo):
    item = create_item(repo)
    approved_v1 = approve_current(repo, item)
    snapshot_v1 = repo.public_snapshot(STAFF, item["id"])

    v2 = repo.edit(STAFF, item["id"], 1, location="Fictional Annex")
    assert v2["revision"] == 2
    assert v2["approval"] is None
    assert v2["sha256"] != approved_v1["sha256"]
    with pytest.raises(NotFound):
        repo.public_snapshot(STAFF, item["id"])

    old = repo.public_snapshot(STAFF, item["id"], 1)
    assert old["sha256"] == snapshot_v1["sha256"]
    assert old["content"]["location"] == "Fictional Main Hall"

    approved_v2 = approve_current(repo, v2)
    assert approved_v2["sha256"] == v2["sha256"]
    assert approved_v2["sha256"] != approved_v1["sha256"]


def test_idempotent_receipt_links_and_restart_retain_versions(repo):
    item = create_item(repo)
    first = repo.link_receipts(STAFF, item["id"], 1, "article-1", 7)
    assert first["records_receipt"] is None
    again = repo.link_receipts(STAFF, item["id"], 1, "article-1", 7)
    assert again["created_at"] == first["created_at"]

    receipt = {"receipt_id": "receipt-1", "archive_sha256": "a" * 64}
    attached = repo.link_receipts(STAFF, item["id"], 1, "article-1", 7, receipt)
    assert attached["records_receipt"] == receipt
    same = repo.link_receipts(STAFF, item["id"], 1, "article-1", 7, receipt)
    assert same["records_receipt"] == receipt

    with pytest.raises(Conflict):
        repo.link_receipts(
            STAFF, item["id"], 1, "article-1", 7, {"receipt_id": "different"}
        )
    with pytest.raises(Conflict):
        repo.link_receipts(STAFF, item["id"], 1, "article-2", 7)

    approve_current(repo, item)
    assert repo.public_snapshot(STAFF, item["id"])["sha256"] == item["sha256"]

    reopened = LibraryPublicationPgRepository(repo.engine)
    stored = reopened.get(STAFF, item["id"])
    assert stored["sha256"] == item["sha256"]
    assert stored["links"][0]["records_receipt"] == receipt
    assert reopened.public_snapshot(STAFF, item["id"])["links"][0]["article_id"] == "article-1"


def _counts(engine):
    with engine.connect() as connection:
        return {
            "handoffs": connection.execute(
                sa.text("SELECT count(*) FROM townlight_core_handoffs")
            ).scalar(),
            "receipts": connection.execute(
                sa.text("SELECT count(*) FROM townlight_core_handoff_receipts")
            ).scalar(),
            "links": connection.execute(
                sa.text("SELECT count(*) FROM townlight_core_source_links")
            ).scalar(),
        }


def test_link_writes_one_handoff_and_one_receipt(repo):
    item = create_item(repo)
    approve_current(repo, item)
    receipt = {"receipt_id": "receipt-1", "archive_sha256": "a" * 64}

    repo.link_receipts(STAFF, item["id"], 1, "article-1", 7, receipt)

    assert _counts(repo.engine) == {"handoffs": 1, "receipts": 1, "links": 1}
    with repo.engine.connect() as connection:
        handoff = (
            connection.execute(
                sa.text(
                    "SELECT source_id, source_revision, approval_ref, correlation_id, "
                    "idempotency_key, payload_json, status FROM townlight_core_handoffs"
                )
            )
            .mappings()
            .one()
        )
        delivered = (
            connection.execute(
                sa.text(
                    "SELECT receipt_json FROM townlight_core_handoff_receipts"
                )
            )
            .mappings()
            .one()
        )
    assert handoff["source_id"] == item["id"]
    assert handoff["source_revision"] == 1
    assert handoff["approval_ref"] == f"approver-1:{item['sha256']}"
    assert handoff["correlation_id"] == f"library:{item['id']}:1"
    assert handoff["idempotency_key"] == f"{item['id']}:1:article-1:7"
    assert handoff["payload_json"] == {
        "identifier": item["id"],
        "source_revision": 1,
        "sha256": item["sha256"],
        "article_id": "article-1",
        "article_revision": 7,
    }
    assert handoff["status"] == "delivered"
    assert delivered["receipt_json"] == {
        "article_id": "article-1",
        "article_revision": 7,
        "records_receipt": receipt,
    }


def test_exact_retry_returns_first_receipt_and_links_nothing(repo):
    item = create_item(repo)
    approve_current(repo, item)
    receipt = {"receipt_id": "receipt-1", "archive_sha256": "a" * 64}

    first = repo.link_receipts(STAFF, item["id"], 1, "article-1", 7, receipt)
    before = _counts(repo.engine)
    again = repo.link_receipts(STAFF, item["id"], 1, "article-1", 7, receipt)

    assert again == first
    assert _counts(repo.engine) == before == {
        "handoffs": 1,
        "receipts": 1,
        "links": 1,
    }
    with repo.engine.connect() as connection:
        stored = connection.execute(
            sa.text("SELECT receipt_json FROM townlight_core_handoff_receipts")
        ).scalar_one()
    assert stored == {
        "article_id": "article-1",
        "article_revision": 7,
        "records_receipt": receipt,
    }


def test_different_article_revision_makes_a_new_handoff(repo):
    item = create_item(repo)
    repo.link_receipts(STAFF, item["id"], 1, "article-1", 7)

    edited = repo.edit(STAFF, item["id"], 1, title="Fictional New Title")
    repo.link_receipts(STAFF, edited["id"], 2, "article-1", 8)

    assert _counts(repo.engine) == {"handoffs": 2, "receipts": 2, "links": 2}
    with repo.engine.connect() as connection:
        keys = connection.execute(
            sa.text("SELECT idempotency_key FROM townlight_core_handoffs ORDER BY created_at")
        ).scalars().all()
    assert keys == [
        f"{item['id']}:1:article-1:7",
        f"{item['id']}:2:article-1:8",
    ]


def test_invalid_inputs_rejected(repo):
    with pytest.raises(InvalidInput):
        repo.create(STAFF, title="x", starts_at="2026-01-01T00:00:00", location="y", description="z")
    with pytest.raises(InvalidInput):
        repo.create(
            STAFF,
            title="x",
            starts_at="2026-01-01T00:00:00Z",
            location="y",
            description="z",
            unknown="nope",
        )
    item = create_item(repo)
    with pytest.raises(Conflict):
        repo.edit(STAFF, item["id"], 99, title="x")
