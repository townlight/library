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

The Windows component depends on `townlight-core==1.3.0.dev4`; historical foundation v0.1.1 used the older `civiccore` pin.

When IT configures the local workpaper database connection, program answers and collection guidance are saved. Without it, Townlight Library remains deterministic and stateless.

## License

Code: Apache-2.0. See [LICENSE](LICENSE).
Documentation: CC BY 4.0 ([LICENSE-DOCS](LICENSE-DOCS)).
