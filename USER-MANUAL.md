<a id="civiclibrary-user-manual"></a>

# Townlight Library User Manual

Townlight Library 0.2.0 is included in Townlight Windows 1.12.0.1. Approve the source in Library, review and deliver it in Communications, then link the exact published archive from Records.

[Signed Windows installer and acceptance](https://github.com/townlight/townlight/releases/tag/townlight-windows-v1.12.0.1) · [Townlight staff integration guide](https://github.com/townlight/townlight/blob/main/docs/windows-utilities-library-elections.md) · [Versions and modules](https://townlight.github.io/versions.html)

This module is released as part of the Townlight Windows suite. For the current release, see [Townlight Windows 1.12.0.1](https://github.com/townlight/townlight/releases/tag/townlight-windows-v1.12.0.1).

## Before you begin

Use an authorized staff account in Townlight Windows. A shared installation uses the Townlight staff host. Check configured module access and the resident portal before a publication or resident delivery.

## Approve and publish library programs

1. Create a program draft with a title, date, time, location, public description, and any private notes in the staff field.
2. Have an authorized local administrator approve the exact saved revision.
3. Send the approved revision to Communications. Review, approve, and schedule the prepared draft for the public website and resident email.
4. After delivery, read the public article and its source citation. Verify the exact publication, then archive that revision in Records.
5. Attach or confirm the article ID and revision in Library. The verified Records receipt links the source, article revision, and archive.

Keep patron data in the library system. This workflow covers public program information and excludes patron accounts, program registration, circulation, holds, fines, and ILS integration.

## Data and recovery

The shared Windows host keeps `library.sqlite3` in its authoritative data root. Follow the Suite backup instructions to preserve the full Data and configuration with writers stopped. After recovery, reopen the original IDs and compare the saved revisions and receipts.

## Verification

Fresh hosted Windows acceptance covered Library publication. On two physical PCs the scheduled portal post, matching test email, and Records archive were verified after the desktop closed. The complete two-PC workflow was interrupted before final sign-off.

## Historical standalone helper setup

These install and API examples describe the historical v0.1.1 foundation.

Install with:

```bash
python -m pip install -e ".[dev]"
python -m uvicorn civiclibrary.main:app --host 127.0.0.1 --port 8143
```

Windows component dependency: `townlight-core==1.3.0.dev4`. Historical v0.1.1 prototype used `civiccore==0.3.0`.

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
