<a id="civiclibrary"></a>

# Townlight Library

Townlight Library 0.2.0 is included in Townlight Windows 1.12.0.1. Approve the source in Library, review and deliver it in Communications, then link the exact published archive from Records.

[Signed Windows installer and acceptance](https://github.com/townlight/townlight/releases/tag/townlight-windows-v1.12.0.1) · [Townlight staff integration guide](https://github.com/townlight/townlight/blob/main/docs/windows-utilities-library-elections.md) · [Versions and modules](https://townlight.github.io/versions.html)

This module is released as part of the Townlight Windows suite. For the current release, see [Townlight Windows 1.12.0.1](https://github.com/townlight/townlight/releases/tag/townlight-windows-v1.12.0.1).

## Windows workflow

Draft the title, schedule, location, description, and private notes. The local administrator approves the exact revision. Send the approved revision to Communications for review, approval, and scheduling. Archive the exact published revision in Records. Verify the Library link.

Keep patron data in the library system. This workflow covers public program information and excludes patron accounts, program registration, circulation, holds, fines, and ILS integration.

See the [user manual](USER-MANUAL.md) for the full procedure and recovery guidance.

## Verification

Fresh hosted Windows acceptance covered Library publication. On two physical PCs the scheduled portal post, matching test email, and Records archive were verified after the desktop closed. The complete two-PC workflow was interrupted before final sign-off.

## Historical standalone foundation

Townlight Library v0.1.1 ships the municipal library support foundation for Townlight: cited library policy Q&A, program and event Q&A, optional database-backed program/collection workpapers, reference assistance over collection metadata, collection development guidance, FastAPI runtime, public sample UI, docs, tests, browser QA, and release gates.

It is not an integrated library system, patron-record access path, circulation workflow, holds or fines system, replacement for professional reference service, live LLM runtime, or library connector.

Install:

```bash
python -m pip install -e ".[dev]"
python -m uvicorn civiclibrary.main:app --host 127.0.0.1 --port 8143
```

The Windows component depends on `townlight-core==1.3.0.dev4`; historical foundation v0.1.1 used the older `civiccore` pin.

Set `CIVICLIBRARY_WORKPAPER_DB_URL` to persist program answers and collection guidance. Without it, Townlight Library remains deterministic and stateless.

## License

Code: Apache-2.0. See [LICENSE](LICENSE).
Documentation: CC BY 4.0 ([LICENSE-DOCS](LICENSE-DOCS)).
