from __future__ import annotations

from pathlib import Path

from fastapi.testclient import TestClient

from civiclibrary.main import app, _dispose_workpaper_repository
from civiclibrary.persistence import LibraryWorkpaperRepository
from civiclibrary.programs import LibraryProgram


client = TestClient(app)
STAFF_HEADERS = {
    "X-CivicLibrary-Staff-Key": "test-secret",
    "X-CivicLibrary-Role": "staff",
}
PROGRAM = LibraryProgram("Teen craft night", "teens", "2026-05-10", "Accessible room")


def test_repository_persists_program_answer_and_collection_guidance(tmp_path: Path) -> None:
    db_path = tmp_path / "civiclibrary.db"
    db_url = f"sqlite+pysqlite:///{db_path.as_posix()}"
    repository = LibraryWorkpaperRepository(db_url=db_url)
    answer = repository.create_program_answer(question="teen events", programs=[PROGRAM])
    guidance = repository.create_collection_guidance(
        topic="local history", considerations=["community demand"]
    )
    repository.engine.dispose()
    reloaded = LibraryWorkpaperRepository(db_url=db_url)
    stored_answer = reloaded.get_program_answer(answer.answer_id)
    stored_guidance = reloaded.get_collection_guidance(guidance.guidance_id)
    reloaded.engine.dispose()
    assert stored_answer is not None
    assert stored_answer.accessibility_review_required is True
    assert stored_guidance is not None
    assert stored_guidance.librarian_review_required is True
    db_path.unlink()


def test_library_persistence_api_round_trip(monkeypatch, tmp_path: Path) -> None:
    db_path = tmp_path / "civiclibrary-api.db"
    monkeypatch.setenv("CIVICLIBRARY_WORKPAPER_DB_URL", f"sqlite+pysqlite:///{db_path.as_posix()}")
    monkeypatch.setenv("CIVICLIBRARY_STAFF_API_KEY", "test-secret")
    headers = {
        "X-CivicLibrary-Role": "staff",
        "X-CivicLibrary-Staff-Key": "test-secret",
    }
    _dispose_workpaper_repository()
    created_answer = client.post(
        "/api/v1/civiclibrary/program-answer",
        headers=headers,
        json={"question": "teen events", "programs": [PROGRAM.__dict__]},
    )
    answer_id = created_answer.json()["answer_id"]
    fetched_answer = client.get(f"/api/v1/civiclibrary/program-answer/{answer_id}", headers=headers)
    created_guidance = client.post(
        "/api/v1/civiclibrary/collection-guidance",
        headers=headers,
        json={"topic": "local history", "considerations": ["community demand"]},
    )
    guidance_id = created_guidance.json()["guidance_id"]
    fetched_guidance = client.get(
        f"/api/v1/civiclibrary/collection-guidance/{guidance_id}", headers=headers
    )
    _dispose_workpaper_repository()
    monkeypatch.delenv("CIVICLIBRARY_WORKPAPER_DB_URL")
    assert created_answer.status_code == 200
    assert fetched_answer.status_code == 200
    assert fetched_answer.json()["programs"][0]["title"] == "Teen craft night"
    assert created_guidance.status_code == 200
    assert fetched_guidance.status_code == 200
    assert fetched_guidance.json()["topic"] == "local history"
    db_path.unlink()


def test_get_program_without_persistence_returns_actionable_503(monkeypatch) -> None:
    monkeypatch.setenv("CIVICLIBRARY_STAFF_API_KEY", "test-secret")
    monkeypatch.delenv("CIVICLIBRARY_WORKPAPER_DB_URL", raising=False)
    _dispose_workpaper_repository()
    response = client.get(
        "/api/v1/civiclibrary/program-answer/example", headers=STAFF_HEADERS
    )
    assert response.status_code == 503
    assert "Set CIVICLIBRARY_WORKPAPER_DB_URL" in response.json()["detail"]["fix"]


def test_stateless_workpaper_routes_require_staff_key(monkeypatch) -> None:
    monkeypatch.setenv("CIVICLIBRARY_STAFF_API_KEY", "test-secret")
    monkeypatch.delenv("CIVICLIBRARY_WORKPAPER_DB_URL", raising=False)
    _dispose_workpaper_repository()
    anonymous_requests = (
        (
            "POST",
            "/api/v1/civiclibrary/program-answer",
            {"question": "teen events", "programs": [PROGRAM.__dict__]},
        ),
        ("GET", "/api/v1/civiclibrary/program-answer/example", None),
        (
            "POST",
            "/api/v1/civiclibrary/collection-guidance",
            {"topic": "local history", "considerations": ["community demand"]},
        ),
        ("GET", "/api/v1/civiclibrary/collection-guidance/example", None),
    )
    for method, path, payload in anonymous_requests:
        response = client.request(method, path, json=payload)
        assert response.status_code == 403, path
        assert response.json()["detail"]["message"] == "Staff role required."

    wrong_key = client.post(
        "/api/v1/civiclibrary/program-answer",
        headers={
            "X-CivicLibrary-Role": "staff",
            "X-CivicLibrary-Staff-Key": "wrong-key",
        },
        json={"question": "teen events", "programs": [PROGRAM.__dict__]},
    )
    assert wrong_key.status_code == 403
    assert wrong_key.json()["detail"]["message"] == "Staff API key is missing or invalid."

    monkeypatch.delenv("CIVICLIBRARY_STAFF_API_KEY", raising=False)
    unconfigured = client.post(
        "/api/v1/civiclibrary/collection-guidance",
        headers=STAFF_HEADERS,
        json={"topic": "local history", "considerations": ["community demand"]},
    )
    assert unconfigured.status_code == 503
    assert "Staff API key auth is not configured." in unconfigured.text


def test_get_guidance_missing_id_returns_actionable_404(monkeypatch, tmp_path: Path) -> None:
    db_path = tmp_path / "civiclibrary-missing.db"
    monkeypatch.setenv("CIVICLIBRARY_WORKPAPER_DB_URL", f"sqlite+pysqlite:///{db_path.as_posix()}")
    monkeypatch.setenv("CIVICLIBRARY_STAFF_API_KEY", "test-secret")
    headers = {
        "X-CivicLibrary-Role": "staff",
        "X-CivicLibrary-Staff-Key": "test-secret",
    }
    _dispose_workpaper_repository()
    response = client.get("/api/v1/civiclibrary/collection-guidance/missing", headers=headers)
    _dispose_workpaper_repository()
    monkeypatch.delenv("CIVICLIBRARY_WORKPAPER_DB_URL")
    assert response.status_code == 404
    assert "POST /api/v1/civiclibrary/collection-guidance" in response.json()["detail"]["fix"]
    db_path.unlink()
