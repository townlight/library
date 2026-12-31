<a id="civiclibrary-user-manual"></a>

# Townlight Library User Manual

Townlight Library 0.2.0 is included in Townlight for Windows 1.13.0.3. Approve the source in Library, review and deliver it in Communications, then link the exact published archive from Records.

[Signed Windows beta 1.13.0.3](https://github.com/townlight/townlight/releases/tag/townlight-windows-v1.13.0.3) · [Download signed MSI](https://github.com/townlight/townlight/releases/download/townlight-windows-v1.13.0.3/Townlight-Windows-x64-1.13.0.3.msi) · [Checksums](https://github.com/townlight/townlight/releases/download/townlight-windows-v1.13.0.3/SHA256SUMS-Windows-1.13.0.3.txt) · [Acceptance](https://github.com/townlight/townlight/releases/download/townlight-windows-v1.13.0.3/ACCEPTANCE-Windows-1.13.0.3.md) · [Townlight staff integration guide](https://github.com/townlight/townlight/blob/main/docs/windows-utilities-library-elections.md) · [Versions and modules](https://townlight.github.io/versions.html)

This module is released as part of the Townlight Windows suite. For the current release, see [Townlight for Windows 1.13.0.3](https://github.com/townlight/townlight/releases/tag/townlight-windows-v1.13.0.3).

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

The shared Windows host keeps Library workpapers in the shared PostgreSQL database when it is available; it is available in the Townlight for Windows 1.13.0.3 installation. On first start, existing data in `library.sqlite3` is copied once into PostgreSQL; the SQLite file stays unchanged. Follow the Suite backup instructions to preserve the full Data and configuration with writers stopped. After recovery, reopen the original IDs and compare the saved revisions and receipts.

## Windows 1.13.0.3 current release

Townlight for Windows 1.13.0.3 is the current signed public beta. See the [release notes](https://github.com/townlight/townlight/releases/tag/townlight-windows-v1.13.0.3) and [acceptance record](https://github.com/townlight/townlight/releases/download/townlight-windows-v1.13.0.3/ACCEPTANCE-Windows-1.13.0.3.md).

Townlight for Windows 1.13.0.3 was tested on the exact signed installer: a fresh installation and an upgrade from 1.13.0.2 passed in strict mode, and uninstall kept every city data file unchanged. These tests use synthetic data and a test portal, not real city data.

## Historical standalone helper setup

These historical notes describe the v0.1.1 foundation; the Windows 1.13.0.3 installation is the path for city staff. The Windows 1.13.0.3 MSI ships Townlight Core 1.3.0.dev4; on unreleased `main`, Townlight Library 0.2.0 depends on Townlight Core 1.3.0.dev6; the historical 0.1.1 prototype used civiccore 0.3.0.

Optional persistence: when IT configures the local workpaper database connection, program answers and collection guidance are saved as workpaper records. Leave it unconfigured for deterministic stateless operation.

## Agent-Ready Standard v1.0

### For Non-Technical Users

Townlight Library publishes a small public discovery surface for automated assistants: `/robots.txt`, `/llms.txt`, and a read-only OpenAPI description at `/api/v1/public/openapi.json`. Public agents can read the root status JSON and the public library page at `/civiclibrary`, and use the public library helper POST routes (`/api/v1/civiclibrary/policy-answer` and `/api/v1/civiclibrary/reference-search`). AI model training crawlers are off by default.

Staff can turn public-agent access on or off and set a per-minute rate limit through the authenticated Agent Access API (`/api/v1/agent/policy`). These Agent Access controls are part of the unreleased standalone service API on `main`, not the Windows app. Turning public-agent access off also pauses the shared public routes (`/`, `/civiclibrary`, and the public library helper POST routes) for human visitors until it is turned back on; `/health` and `/robots.txt` stay available, and the persisted library workpaper routes keep working. Delegated agent access is off until a staff operator mints a scoped token and enables it. The persisted library workpaper routes (`POST /api/v1/civiclibrary/program-answer`, `GET /api/v1/civiclibrary/program-answer/{answer_id}`, `POST /api/v1/civiclibrary/collection-guidance`, `GET /api/v1/civiclibrary/collection-guidance/{guidance_id}`), Agent Access controls, and API documentation pages are blocked for delegated agent tokens. When `CIVICLIBRARY_WORKPAPER_DB_URL` is configured, the four persisted library workpaper routes require the `X-CivicLibrary-Staff-Key` staff key matching `CIVICLIBRARY_STAFF_API_KEY` plus `X-CivicLibrary-Role: staff` (without persistence configured they remain stateless helpers without a login check); Agent Access controls always require the staff key.

### For IT and Technical Staff

- Discovery endpoints: `GET /robots.txt`, `GET /llms.txt`, `GET /api/v1/public/openapi.json`.
- Public routes (policy and shared per-client rate limit): `GET /`, `GET /civiclibrary`, and `POST /api/v1/civiclibrary/policy-answer`, `POST /api/v1/civiclibrary/reference-search`; `GET /health` and `GET /robots.txt` are exempt.
- Persisted library workpaper routes (agent tokens blocked; not public and not rate-limited): `POST /api/v1/civiclibrary/program-answer`, `GET /api/v1/civiclibrary/program-answer/{answer_id}`, `POST /api/v1/civiclibrary/collection-guidance`, `GET /api/v1/civiclibrary/collection-guidance/{guidance_id}`. Agent tokens are blocked on all four. The two POST routes persist workpaper records when `CIVICLIBRARY_WORKPAPER_DB_URL` is configured (stateless otherwise), and the two GET retrieval routes return 503 when persistence is not configured; when `CIVICLIBRARY_WORKPAPER_DB_URL` is configured, all four require the `X-CivicLibrary-Staff-Key` staff key (`CIVICLIBRARY_STAFF_API_KEY`) with `X-CivicLibrary-Role: staff` (without persistence configured they remain stateless helpers without a login check).
- Operator controls (human operator staff-key session: `X-CivicLibrary-Staff-Key` matching `CIVICLIBRARY_STAFF_API_KEY` plus `X-CivicLibrary-Role: staff`; unconfigured key 503, wrong role or missing/invalid key 403; API-only on unreleased `main`, dedicated UI/CLI pending): `GET/PUT /api/v1/agent/policy`, `GET/POST /api/v1/agent/tokens`, `DELETE /api/v1/agent/tokens/{id}`, `GET /api/v1/agent/audit`.
- API docs and docs assets (`/openapi.json`, `/docs`, `/redoc`, `/favicon.ico`, `/docs/oauth2-redirect`): agent tokens blocked.
- Delegated MCP endpoint: `POST /api/v1/agent/mcp` (JSON-RPC 2.0; default off; scoped `Authorization: Bearer tl_agent_...` tokens; tool `library_health`).
- Environment defaults: `CIVICLIBRARY_PUBLIC_AGENTS_ENABLED` (default true), `CIVICLIBRARY_AI_TRAINING_ALLOWED` (default false), `CIVICLIBRARY_DELEGATED_AGENTS_ENABLED` (default false), the rate-limit environment variable documented in `docs/AGENT-API.md` (default 60), `CIVICLIBRARY_AGENT_ACCESS_PATH` (sidecar path). Invalid boolean values fail closed; invalid rate-limit values fall back to 60; once the sidecar exists, it wins over environment defaults.
- Behind a reverse proxy, start the app with uvicorn `--proxy-headers --forwarded-allow-ips=<gateway IP>` (never `*`) so per-client rate limits see the real client address.
- See `docs/AGENT-API.md` for the full route and policy reference, and `install-manifest.json` for the Windows 1.13.0.3 Level 1 manifest.

### Agent-Ready architecture

```mermaid
flowchart LR
  Agent["Public agent or delegated MCP agent"] --> Disc["Discovery: /robots.txt, /llms.txt, /api/v1/public/openapi.json"]
  Disc --> Public["Public routes: /, /health, /civiclibrary, public helper POST routes"]
  Agent --> MCP["POST /api/v1/agent/mcp (scoped Bearer token, default off)"]
  Operator["Human operator (staff key)"] --> Controls["Agent Access API (policy, tokens, audit)"]
  Controls --> Sidecar["Agent Access sidecar (policy, tokens, audit log)"]
  Sidecar --> Gate["Public-agent OFF switch and shared rate limit"]
  Gate --> Public
  Sidecar --> MCP
```

## Architecture

![Townlight Library architecture](docs/architecture-civiclibrary.svg)

Townlight Library is a module on top of Townlight Core. The module is at version 0.2.0; the historical 0.1.1 foundation was deterministic and local: no patron-record access, circulation actions, holds, fines, ILS replacement, live LLM calls, or connector runtime is shipped.
