<a id="civiclibrary-user-manual"></a>

# Townlight Library User Manual

## Candidate Windows 0.2.0 workflow

This section describes the Windows 1.11.0.1 candidate source under qualification, outside the known-good released 1.10.0.1 baseline; no release is claimed.

Staff save a program entry with title, date, time, location, description, and private notes, then review the saved revision and hash. An authorized local admin approves the source. Approval does not publish. Handoff fills the existing Communications draft without autosave or publication; staff run review, approve, and schedule for the website and email. After publication, archive the exact Records entry, then verify the durable source, article, and archive links. The verified article id and article revision refresh the Records receipt. Historical revisions remain readable after restart. An SMTP receipt does not mean a human read the email. Private notes are excluded via the public allowlist.

## Non-Technical Staff

Townlight Library helps library staff prepare cited policy answers, answer program and event questions, search collection metadata, draft collection-development guidance, and optionally retrieve saved program/collection workpapers.

Librarians remain responsible for every answer, reference result, and collection guidance note. Townlight Library does not access patron records, connect to an ILS, manage circulation, place holds, assess fines, replace professional reference service, or replace library systems of record.

## IT / Technical (historical prototype)

The following install and API documentation is for the historical v0.1.1 prototype foundation; it is not the current Windows source workflow.

Install with:

```bash
python -m pip install -e ".[dev]"
python -m uvicorn civiclibrary.main:app --host 127.0.0.1 --port 8143
```

Current candidate runtime dependency: `townlight-core==1.3.0.dev2`. Historical v0.1.1 prototype used `civiccore==0.3.0`.

Optional persistence: set `CIVICLIBRARY_WORKPAPER_DB_URL` to enable SQLAlchemy-backed program answer and collection-guidance records. Leave it unset for deterministic stateless operation.

Primary endpoints:

- `GET /health` - service and Townlight Core version.
- `GET /civiclibrary` - public sample UI.
- `POST /api/v1/civiclibrary/policy-answer` - cited library policy answer draft.
- `POST /api/v1/civiclibrary/program-answer` - program and event answer draft.
- `POST /api/v1/civiclibrary/reference-search` - collection-metadata reference search.
- `POST /api/v1/civiclibrary/collection-guidance` - collection-development guidance draft.

## Architecture

![Townlight Library architecture](docs/architecture-civiclibrary.svg)

Townlight Library is a module on top of Townlight Core. v0.1.1 is deterministic and local: no patron-record access, circulation actions, holds, fines, ILS replacement, live LLM calls, or connector runtime is shipped.
