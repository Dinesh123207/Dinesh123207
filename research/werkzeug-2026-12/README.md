# Werkzeug Security & Parser Hardening Notes (`2026-12`)

Archived research notes, verification scripts, and test results from auditing `pallets/werkzeug` at commit `8c997aa1b7b7ebdf837be46896f26e1ac5d57ef9` (`3.2.0.dev`).

## Saved Files
- `WERKZEUG_FINDINGS_EVIDENCE.md` — Complete technical evidence dossier covering 5 findings, `git blame` provenance, verbatim Python `3.12.8` outputs, negative controls, and proposed fixes.
- `FOLDER_SUMMARY.md` — Local workspace directory and file-path map from the audit session.
- `verify_evidence_complete.py` — Deterministic verification script (SHA-256: `F3256C32A8A2B5B4D99919353F4745A6CE8F0189C990A69631EBA78E535FA35E`).
- `verify_werkzeug.py` — Initial reproduction script.

## Fork Branch
- Branch: https://github.com/Dinesh123207/werkzeug/tree/fix/parser-and-encoding-issues
- Commits on top of `8c997aa1`:
  - `2cc022c0` — `fix: escape ASCII control chars 0x1A-0x1F in dump_cookie`
  - `f40965ea` — `fix: handle invalid UTF-8 bytes in cookie, query, and header decoding`
  - `2a5fa7b5` — `fix: resolve PR #3383 edge cases in header option parsing`
  - `4ffc38c1` — `fix: preserve partial multipart boundaries with dashes or trailing whitespace`
  - `b8e70ca2` — `fix: split CSP directives on tab separators in from_header`

## Local Check Results on `b8e70ca2` (CPython `3.15.3`, `--no-group pre-commit`)
- **`pytest -q`:** `1052 passed, 1 skipped in 26.84s` (exit `0`)
- **`mypy` (strict, 56 files):** `0` errors in modified files (12 pre-existing Windows platform errors in `_reloader.py`, `serving.py`, and `debug/__init__.py`)
- **`ruff check`:** `1` error — `E501 Line too long (89 > 88)` at `tests/test_formparser.py:408`
- **Remaining gap from Finding 2:** `src/werkzeug/formparser.py:324` (`stream.read().decode()` inside `_FormDataParser._parse_urlencoded`) still needs `errors="werkzeug.url_quote"` and a test.

*(Excluded from this archive: full `werkzeug`/`bughunters`/`markupsafe` clones, portable Python binaries, and `uv` caches. Profile root `README.md` was left unchanged.)*
