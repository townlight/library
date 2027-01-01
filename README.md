<a id="civiclibrary"></a>

# Townlight Library

Townlight Library, in the Townlight for Windows public beta, lets library staff approve public program information, publish it through Communications and archive it in Records. [A Fork Commons project](https://forkcommons.org/townlight.html#shipping-now).

Townlight Library 0.2.0 is included in Townlight for Windows 1.13.0.3. Approve the source in Library, review and deliver it in Communications, then link the exact published archive from Records.

[Signed Windows beta 1.13.0.3](https://github.com/townlight/townlight/releases/tag/townlight-windows-v1.13.0.3) · [Download signed MSI](https://github.com/townlight/townlight/releases/download/townlight-windows-v1.13.0.3/Townlight-Windows-x64-1.13.0.3.msi) · [Checksums](https://github.com/townlight/townlight/releases/download/townlight-windows-v1.13.0.3/SHA256SUMS-Windows-1.13.0.3.txt) · [Acceptance](https://github.com/townlight/townlight/releases/download/townlight-windows-v1.13.0.3/ACCEPTANCE-Windows-1.13.0.3.md) · [Townlight staff integration guide](https://github.com/townlight/townlight/blob/main/docs/windows-utilities-library-elections.md) · [Versions and modules](https://townlight.github.io/versions.html)

This module is released as part of the Townlight Windows suite. For the current release, see [Townlight for Windows 1.13.0.3](https://github.com/townlight/townlight/releases/tag/townlight-windows-v1.13.0.3).

## Windows workflow

Draft the title, schedule, location, description, and private notes. The local administrator approves the exact revision. Send the approved revision to Communications for review, approval, and scheduling. Archive the exact published revision in Records. Verify the Library link.

Keep patron data in the library system. This workflow covers public program information and excludes patron accounts, program registration, circulation, holds, fines, and ILS integration.

See the [user manual](USER-MANUAL.md) for the full procedure and recovery guidance.

## Windows 1.13.0.3 current release

Townlight for Windows 1.13.0.3 is the current signed public beta. See the [release notes](https://github.com/townlight/townlight/releases/tag/townlight-windows-v1.13.0.3) and [acceptance record](https://github.com/townlight/townlight/releases/download/townlight-windows-v1.13.0.3/ACCEPTANCE-Windows-1.13.0.3.md).

Townlight for Windows 1.13.0.3 was tested on the exact signed installer: a fresh installation and an upgrade from 1.13.0.2 passed in strict mode, and uninstall kept every city data file unchanged. These tests use synthetic data and a test portal, not real city data.

## Historical standalone foundation

Townlight Library v0.1.1 ships the municipal library support foundation for Townlight: cited library policy Q&A, program and event Q&A, optional database-backed program and collection workpaper (a staff working document that is never published) records, reference assistance over collection metadata, collection development guidance, FastAPI runtime, public sample UI, docs, tests, browser QA, and release gates.

It is not an integrated library system, patron-record access path, circulation workflow, holds or fines system, replacement for professional reference service, live LLM runtime, or library connector.

Developer setup (not needed for the Windows installer):

```bash
python -m pip install -e ".[dev]"
python -m uvicorn civiclibrary.main:app --host 127.0.0.1 --port 8143
```

The Windows component depends on `townlight-core==1.3.0.dev4`; on unreleased `main`, Townlight Library 0.2.0 depends on `townlight-core==1.3.0.dev7`; historical foundation v0.1.1 used the older `civiccore` pin.

When IT configures the local workpaper database connection, program answers and collection guidance are saved. Without it, Townlight Library remains deterministic and stateless.

## Agent-Ready Standard v1.0

Townlight Library implements the [ForkCommons Agent-Ready Standard v1.0](https://github.com/forkcommons/.github/blob/main/docs/AGENT-READY-STANDARD.md).

- **Signed Windows release `townlight-windows-v1.13.0.3`:** Level 1. `install-manifest.json` describes the signed MSI, checksums, silent install, headless bootstrap, and `/health` probe; the MSI ships Townlight Library 0.2.0 with Townlight Core 1.3.0.dev4.
- **Unreleased `main` (Townlight Core 1.3.0.dev7):** Level 3. Adds `/robots.txt`, `/llms.txt`, `/api/v1/public/openapi.json`, operator-managed public-agent policy and shared per-client public rate limit, scoped delegated Bearer tokens, `POST /api/v1/agent/mcp` (tool `library_health`), and a bounded persisted audit log.
- **Public routes:** `GET /health` (exempt), `GET /`, `GET /civiclibrary`, and public compute POST routes `POST /api/v1/civiclibrary/policy-answer` and `POST /api/v1/civiclibrary/reference-search`.
- **Operator controls (API-only on unreleased `main`; dedicated UI/CLI pending):** `/api/v1/agent/policy`, `/api/v1/agent/tokens`, `DELETE /api/v1/agent/tokens/{id}`, and `/api/v1/agent/audit`, secured by the `X-CivicLibrary-Staff-Key` staff key (`CIVICLIBRARY_STAFF_API_KEY`) with `X-CivicLibrary-Role: staff`. Delegated agent access is off until a scoped `tl_agent_...` Bearer token is minted and enabled.
- **Human-only gates:** delegated agent Bearer tokens are blocked on the persisted library workpaper routes (`POST /api/v1/civiclibrary/program-answer`, `GET /api/v1/civiclibrary/program-answer/{answer_id}`, `POST /api/v1/civiclibrary/collection-guidance`, `GET /api/v1/civiclibrary/collection-guidance/{guidance_id}`), Agent Access controls, and API docs (`/openapi.json`, `/docs`, `/redoc`, `/favicon.ico`, `/docs/oauth2-redirect`). The four workpaper routes always require the `X-CivicLibrary-Staff-Key` staff key (`CIVICLIBRARY_STAFF_API_KEY`) with `X-CivicLibrary-Role: staff`, whether or not `CIVICLIBRARY_WORKPAPER_DB_URL` is configured (without persistence configured the two POST routes remain stateless helpers and the two GET retrieval routes return `503`); Agent Access controls always require the staff key. Turning public agent access off returns `403 public_agents_disabled` on the shared public routes and discovery for human visitors until it is turned back on; `/health`, `/robots.txt`, and the persisted workpaper routes keep working.

See [docs/AGENT-API.md](docs/AGENT-API.md) and [docs/llms.txt](docs/llms.txt) for the full route and policy reference.

## License

Code: Apache-2.0. See [LICENSE](LICENSE).
Documentation: CC BY 4.0 ([LICENSE-DOCS](LICENSE-DOCS)).
