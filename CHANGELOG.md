# Changelog

## [0.2.0] - Townlight Windows 1.11.0.1

License note: versions already released keep the license they shipped with (AGPL-3.0-only); new versions are Apache-2.0 for code and CC BY 4.0 for documents.

- Draft the title, schedule, location, description, and private notes. The local administrator approves the exact revision. Send the approved revision to Communications for review, approval, and scheduling. Archive the exact published revision in Records. Verify the Library link.
- Keep patron data in the library system. This workflow covers public program information and excludes patron accounts, program registration, circulation, holds, fines, and ILS integration.
- Fresh hosted Windows acceptance covered Library publication. On two physical PCs the scheduled portal post, matching test email, and Records archive were verified after the desktop closed. The complete two-PC workflow was interrupted before final sign-off. See the [Suite release](https://github.com/townlight/townlight/releases/tag/townlight-windows-v1.11.0.1) for the exact signed installer and evidence.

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
