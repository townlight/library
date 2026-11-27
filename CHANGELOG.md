# Changelog

## [Unreleased 0.2.0]

### Added

- Candidate Windows 1.11.0.1 library program workflow: staff draft with title, date, time, location, description, and private notes; local-admin source approval that does not publish; handoff into the existing Communications preview/review/schedule draft; exact published Records archive and verified durable source/article/archive links.
- New Windows source drafts persist at profile data `library.sqlite3` under host-managed backup and recovery; private notes are excluded via the public allowlist.
- Candidate dependency on `townlight-core==1.3.0.dev2`.

### Pending

- Qualification of the candidate source workflow; no release is claimed.

## [0.1.1] - 2026-04-28

### Added

- Optional SQLAlchemy-backed program answer and collection-guidance workpaper records via `CIVICLIBRARY_WORKPAPER_DB_URL`.
- Program answer and collection-guidance retrieval endpoints for persisted records.

### Changed

- Dependency-alignment release: moved CivicLibrary to `civiccore==0.3.0` while preserving the existing v0.1.0 runtime foundation behavior.
- Updated CI, verification gates, package metadata, docs, runtime tests, landing page, and public UI labels for the v0.1.1 release.

## [0.1.0] - 2026-04-27

### Added

- CivicLibrary runtime foundation with FastAPI health, root, public UI, and deterministic API endpoints.
- Library policy Q&A, program and event Q&A, collection-metadata reference search, and collection-development guidance helpers.
- Professional docs, browser QA artifacts, GitHub community templates, placeholder-import gate, release gate, and package build.
