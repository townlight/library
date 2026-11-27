> **Candidate source — under qualification.** This is the Townlight Library source for the Windows 1.11.0.1 candidate workflow, outside the known-good released Windows 1.10.0.1 baseline. The new public program workflow is under qualification; there is no release yet. Historical examples, package names and dependency pins below describe the older foundation and must not be used as current suite installation instructions. Use the [released Windows suite, current modules and acceptance limits](https://townlight.github.io/versions.html).

<a id="civiclibrary"></a>

# Townlight Library

## Current 0.2.0 candidate source

Townlight Library 0.2.0 candidate adds a staff program workflow for title, date, time, location, description, and private notes. Staff draft entries remain local until an authorized local admin approves the source. Source approval does not publish. Handoff fills the existing Communications preview/review/schedule draft for website and email; staff still review, approve, and schedule it. After publication, the exact Records archive entry and verified durable source, article, and archive links update the article id/article revision and refresh the Records receipt.

Private notes are excluded via the public allowlist. Existing stateless and `CIVICLIBRARY_WORKPAPER_DB_URL` settings govern only the historical prototype helpers; new Windows source drafts persist at profile data `library.sqlite3` under host-managed backup and recovery. No patron, registration, or circulation features are included.

## Historical standalone foundation (v0.1.1)

Townlight Library v0.1.1 ships the municipal library support foundation for Townlight: cited library policy Q&A, program and event Q&A, optional database-backed program/collection workpapers, reference assistance over collection metadata, collection development guidance, FastAPI runtime, public sample UI, docs, tests, browser QA, and release gates.

It is not an integrated library system, patron-record access path, circulation workflow, holds or fines system, replacement for professional reference service, live LLM runtime, or library connector.

Install:

```bash
python -m pip install -e ".[dev]"
python -m uvicorn civiclibrary.main:app --host 127.0.0.1 --port 8143
```

The current candidate module depends on `townlight-core==1.3.0.dev2`; historical foundation v0.1.1 used the older `civiccore` pin.

Set `CIVICLIBRARY_WORKPAPER_DB_URL` to persist program answers and collection guidance. Without it, Townlight Library remains deterministic and stateless.

## License

Code: AGPL-3.0-only, with the TownLight Public Institution Exception for qualifying deployments. See [LICENSE](LICENSE) and [LICENSE-EXCEPTION.md](LICENSE-EXCEPTION.md).
Documentation: CC BY 4.0 ([LICENSE-DOCS](LICENSE-DOCS)).
