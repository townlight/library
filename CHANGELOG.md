# Changelog

## [Unreleased]

### Added

- ForkCommons Agent-Ready Standard v1.0 rollout for unreleased `main` (Townlight Core 1.3.0.dev6): runtime discovery endpoints (`/robots.txt`, `/llms.txt`, `/api/v1/public/openapi.json`), operator-managed public-agent policy and shared per-client public rate limit, scoped delegated Bearer tokens, `POST /api/v1/agent/mcp` (tool `library_health`), and a bounded persisted agent audit log.
- Level 1 `install-manifest.json` for the signed Windows `townlight-windows-v1.13.0.3` release (ships Townlight Library 0.2.0 with Townlight Core 1.3.0.dev4).
- `docs/AGENT-API.md` and `docs/llms.txt` agent discovery guides.
- Human-only gates block delegated agent Bearer tokens on the persisted library workpaper routes (`POST /api/v1/civiclibrary/program-answer`, `GET /api/v1/civiclibrary/program-answer/{answer_id}`, `POST /api/v1/civiclibrary/collection-guidance`, `GET /api/v1/civiclibrary/collection-guidance/{guidance_id}`), Agent Access controls, and API docs (`/openapi.json`, `/docs`, `/redoc`, `/favicon.ico`, `/docs/oauth2-redirect`). The four persisted library workpaper routes always require the `X-CivicLibrary-Staff-Key` staff key (`CIVICLIBRARY_STAFF_API_KEY`) with `X-CivicLibrary-Role: staff`, whether or not `CIVICLIBRARY_WORKPAPER_DB_URL` is configured (without persistence configured the two POST routes remain stateless helpers and the two GET retrieval routes return `503`); Agent Access controls always require the staff key.
- SHA-pinned `agent-manifest` CI job validating the manifest, Draft 2020-12 schema, and `tests/test_agent_ready.py`.

### Changed

- `pyproject.toml` pins `townlight-core==1.3.0.dev6` on unreleased `main`; Windows 1.13.0.3 continues to ship Townlight Core 1.3.0.dev4.
- `README.md`, `README.txt`, `USER-MANUAL.md`, `USER-MANUAL.txt`, `docs/index.html`, and `AGENTS.md` document the Agent-Ready Standard v1.0 surface.
- Pre-existing debt closure: the four persisted library workpaper routes always require the staff key (`X-CivicLibrary-Staff-Key` matching `CIVICLIBRARY_STAFF_API_KEY` with `X-CivicLibrary-Role: staff`), whether or not `CIVICLIBRARY_WORKPAPER_DB_URL` is configured; legacy workflow action tags are pinned to commit SHAs; stale v0.1.1 roadmap/agent-note wording is updated to 0.2.0; and `%0A`/root-path bypass tests were added.

## [0.2.0] - Townlight Windows 1.11.0.1

License note: versions already released keep the license they shipped with (AGPL-3.0-only); new versions are Apache-2.0 for code and CC BY 4.0 for documents.

- Draft the title, schedule, location, description, and private notes. The local administrator approves the exact revision. Send the approved revision to Communications for review, approval, and scheduling. Archive the exact published revision in Records. Verify the Library link.
- Keep patron data in the library system. This workflow covers public program information and excludes patron accounts, program registration, circulation, holds, fines, and ILS integration.
- Fresh hosted Windows acceptance covered Library publication. See the [Suite release](https://github.com/townlight/townlight/releases/tag/townlight-windows-v1.11.0.1) for the exact signed installer and evidence.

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
