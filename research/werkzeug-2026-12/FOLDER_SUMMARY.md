# Workspace Folder Summary — `c:\Users\whfl\Desktop\google`

Complete map of the workspace, cloned repositories, source/test files, documentation, and local scratch files created for verification.

---

## 1. Top-Level Layout (`c:\Users\whfl\Desktop\google`)

| Path | Type | Size | Purpose |
| --- | --- | --- | --- |
| `c:\Users\whfl\Desktop\google\bughunters` | Folder (Git repo) | — | Clone of `https://github.com/google/bughunters.git` (branch `main`). Contains scope lists and past rewarded patch write-ups. |
| `c:\Users\whfl\Desktop\google\werkzeug` | Folder (Git repo) | — | Clone of `https://github.com/Dinesh123207/werkzeug.git` (`origin`), with `upstream` set to `https://github.com/pallets/werkzeug.git` (branch `main`, commit `8c997aa1b7b7ebdf837be46896f26e1ac5d57ef9`). |
| `c:\Users\whfl\Desktop\google\WERKZEUG_FINDINGS_EVIDENCE.md` | File | 33,137 bytes | Detailed technical report of the 5 verified findings, `git blame` provenance, verbatim outputs, and proposed fixes. |
| `c:\Users\whfl\Desktop\google\FOLDER_SUMMARY.md` | File | — | This folder and file map. |

---

## 2. `bughunters\` Reference Repo

### Root files & folders
- `c:\Users\whfl\Desktop\google\bughunters\CONTRIBUTING.md`
- `c:\Users\whfl\Desktop\google\bughunters\LICENSE`
- `c:\Users\whfl\Desktop\google\bughunters\README.md`
- `c:\Users\whfl\Desktop\google\bughunters\bughunters\articles\about\`
- `c:\Users\whfl\Desktop\google\bughunters\bughunters\articles\learn\`
- `c:\Users\whfl\Desktop\google\bughunters\cloud_tiers\cloud-tiers.asciipb`
- `c:\Users\whfl\Desktop\google\bughunters\domain-tiers\README.md`
- `c:\Users\whfl\Desktop\google\bughunters\domain-tiers\external_domains_acquisitions.asciipb`
- `c:\Users\whfl\Desktop\google\bughunters\domain-tiers\external_domains_google.asciipb`
- `c:\Users\whfl\Desktop\google\bughunters\oss-repository-tier\README.md`
- `c:\Users\whfl\Desktop\google\bughunters\oss-repository-tier\external_repositories.txtpb`

### `patch-rewards-program\`
- `c:\Users\whfl\Desktop\google\bughunters\patch-rewards-program\scope.md` — Master list of Tier 1 projects (and link to Tier 2 OSS-Fuzz projects).
- `c:\Users\whfl\Desktop\google\bughunters\patch-rewards-program\rewarded-patches\` — Published examples organized by upstream org/repo:
  - `apache\` (`594933081.md`, `struts\330511857.md`)
  - `chromium\` (`598098567.md`)
  - `google\` (`595609826.md`, `595788929.md`, `595869406.md`, `595870990.md`, `598102075.md`)
  - `hyperium\` (`597704919.md`)
  - `kyverno\` (`598090534.md`, `598449395.md`)
  - `opencv\` (`597774685.md`, `597775605.md`)
  - `openthread\` (`598564517.md`)
  - `pupnp\` (`598363782.md`, `598365794.md`)
  - `radareorg\` (`597581036.md`, `598373860.md`)
  - `rs\cors\` (`336848281.md`)
  - `stable\` (`597740131.md`)
  - `tensorflow\` (`595430314.md`, `597956943.md`)
  - `tink-crypto\` (`597850278.md`)
  - `torvalds\` (`595811632.md`, `597871465.md`, `598084119.md`, `598437195.md`)
  - `tukaani-project\` (`598101844.md`)
  - `zlib-ng\` (`598374987.md`)

---

## 3. `werkzeug\` Repository

### Top-level folders & config files
- `c:\Users\whfl\Desktop\google\werkzeug\.devcontainer\` — Dev container configuration.
- `c:\Users\whfl\Desktop\google\werkzeug\.git\` — Git metadata (`origin` = `Dinesh123207/werkzeug`, `upstream` = `pallets/werkzeug`).
- `c:\Users\whfl\Desktop\google\werkzeug\.github\` — GitHub workflows and repo templates.
- `c:\Users\whfl\Desktop\google\werkzeug\docs\` — Sphinx documentation source.
- `c:\Users\whfl\Desktop\google\werkzeug\examples\` — Example WSGI apps.
- `c:\Users\whfl\Desktop\google\werkzeug\src\` — Library source code (detailed below).
- `c:\Users\whfl\Desktop\google\werkzeug\tests\` — `pytest` test suite and fixtures (detailed below).
- `c:\Users\whfl\Desktop\google\werkzeug\.editorconfig` (246 bytes)
- `c:\Users\whfl\Desktop\google\werkzeug\.gitattributes` (194 bytes)
- `c:\Users\whfl\Desktop\google\werkzeug\.gitignore` (82 bytes)
- `c:\Users\whfl\Desktop\google\werkzeug\.pre-commit-config.yaml` (874 bytes)
- `c:\Users\whfl\Desktop\google\werkzeug\.readthedocs.yaml` (252 bytes)
- `c:\Users\whfl\Desktop\google\werkzeug\CHANGES.rst` (149,218 bytes) — Changelog.
- `c:\Users\whfl\Desktop\google\werkzeug\LICENSE.txt` (1,503 bytes) — BSD-3-Clause license.
- `c:\Users\whfl\Desktop\google\werkzeug\pyproject.toml` (5,643 bytes) — Project metadata, Python `>=3.11`, dependencies, `pytest`/`mypy`/`ruff`/`tox` config.
- `c:\Users\whfl\Desktop\google\werkzeug\README.md` (2,835 bytes) — Overview and simple WSGI example.
- `c:\Users\whfl\Desktop\google\werkzeug\uv.lock` (360,846 bytes) — Locked dependency graph for `uv`.

---

## 4. `werkzeug\src\werkzeug\` Source Files

*(Note: `__pycache__\` subdirectories contain compiled `.pyc` files generated when Python `3.12.8` imported these modules during local verification; they are ignored by `.gitignore`.)*

### Core modules
- `c:\Users\whfl\Desktop\google\werkzeug\src\werkzeug\__init__.py` — Public top-level exports (`run_simple`, `Client`, `Request`, `Response`).
- `c:\Users\whfl\Desktop\google\werkzeug\src\werkzeug\_header_property.py` — Descriptors for typed HTTP header properties.
- `c:\Users\whfl\Desktop\google\werkzeug\src\werkzeug\_internal.py` — Internal helpers (`_plain_int`, `_wsgi_decoding_dance`, `_log`).
- `c:\Users\whfl\Desktop\google\werkzeug\src\werkzeug\_reloader.py` — Dev server auto-reloader.
- `c:\Users\whfl\Desktop\google\werkzeug\src\werkzeug\exceptions.py` — HTTP exception classes (`BadRequest`, `NotFound`, `SecurityError`, etc.).
- `c:\Users\whfl\Desktop\google\werkzeug\src\werkzeug\formparser.py` — `MultiPartParser` and `_FormDataParser` (urlencoded & multipart parsing).
- `c:\Users\whfl\Desktop\google\werkzeug\src\werkzeug\http.py` — HTTP header, cookie, date, ETag, and quote/unquote parsers & dumpers.
- `c:\Users\whfl\Desktop\google\werkzeug\src\werkzeug\local.py` — Context-local proxies and stacks.
- `c:\Users\whfl\Desktop\google\werkzeug\src\werkzeug\py.typed` — PEP 561 typing marker.
- `c:\Users\whfl\Desktop\google\werkzeug\src\werkzeug\security.py` — `generate_password_hash`, `check_password_hash`, `safe_join`.
- `c:\Users\whfl\Desktop\google\werkzeug\src\werkzeug\serving.py` — Development WSGI/HTTP server and `DechunkedInput`.
- `c:\Users\whfl\Desktop\google\werkzeug\src\werkzeug\test.py` — `Client`, `EnvironBuilder`, and test utilities.
- `c:\Users\whfl\Desktop\google\werkzeug\src\werkzeug\testapp.py` — Built-in sample WSGI app.
- `c:\Users\whfl\Desktop\google\werkzeug\src\werkzeug\urls.py` — `uri_to_iri`, `iri_to_uri`, `werkzeug.url_quote` codec error handler.
- `c:\Users\whfl\Desktop\google\werkzeug\src\werkzeug\user_agent.py` — `UserAgent` helper.
- `c:\Users\whfl\Desktop\google\werkzeug\src\werkzeug\utils.py` — `secure_filename`, `redirect`, `send_file`, `send_from_directory`, `import_string`, `find_modules`.
- `c:\Users\whfl\Desktop\google\werkzeug\src\werkzeug\wsgi.py` — `ClosingIterator`, `_RangeWrapper`, `_LimitedStream`, `_FileWrapper`.

### `datastructures\` — Typed HTTP data structures
- `c:\Users\whfl\Desktop\google\werkzeug\src\werkzeug\datastructures\__init__.py`
- `c:\Users\whfl\Desktop\google\werkzeug\src\werkzeug\datastructures\accept.py` — `Accept`, `MIMEAccept`, `LanguageAccept`.
- `c:\Users\whfl\Desktop\google\werkzeug\src\werkzeug\datastructures\auth.py` — `Authorization`, `WWWAuthenticate`.
- `c:\Users\whfl\Desktop\google\werkzeug\src\werkzeug\datastructures\cache_control.py` — `RequestCacheControl`, `ResponseCacheControl`.
- `c:\Users\whfl\Desktop\google\werkzeug\src\werkzeug\datastructures\callback.py` — `CallbackDict`.
- `c:\Users\whfl\Desktop\google\werkzeug\src\werkzeug\datastructures\csp.py` — `ContentSecurityPolicy`.
- `c:\Users\whfl\Desktop\google\werkzeug\src\werkzeug\datastructures\etag.py` — `ETag`, `ETagSet`.
- `c:\Users\whfl\Desktop\google\werkzeug\src\werkzeug\datastructures\file_storage.py` — `FileStorage`.
- `c:\Users\whfl\Desktop\google\werkzeug\src\werkzeug\datastructures\headers.py` — `Headers`, `EnvironHeaders`.
- `c:\Users\whfl\Desktop\google\werkzeug\src\werkzeug\datastructures\mixins.py` — Mixins for header/dict immutability.
- `c:\Users\whfl\Desktop\google\werkzeug\src\werkzeug\datastructures\multi.py` — `MultiDict`, `MultiMapping`, `CombinedMultiDict`.
- `c:\Users\whfl\Desktop\google\werkzeug\src\werkzeug\datastructures\range.py` — `IfRange`, `Range`, `ContentRange`.
- `c:\Users\whfl\Desktop\google\werkzeug\src\werkzeug\datastructures\set.py` — `HeaderSet`.
- `c:\Users\whfl\Desktop\google\werkzeug\src\werkzeug\datastructures\structures.py` — General structure types.

### `debug\` — Interactive debugger
- `c:\Users\whfl\Desktop\google\werkzeug\src\werkzeug\debug\__init__.py` — `DebuggedApplication`, PIN & cookie auth.
- `c:\Users\whfl\Desktop\google\werkzeug\src\werkzeug\debug\console.py` — Browser console & `ThreadedStream`.
- `c:\Users\whfl\Desktop\google\werkzeug\src\werkzeug\debug\repr.py` — HTML object repr helpers.
- `c:\Users\whfl\Desktop\google\werkzeug\src\werkzeug\debug\tbtools.py` — Traceback formatting & rendering.
- `c:\Users\whfl\Desktop\google\werkzeug\src\werkzeug\debug\shared\console.png`
- `c:\Users\whfl\Desktop\google\werkzeug\src\werkzeug\debug\shared\debugger.js`
- `c:\Users\whfl\Desktop\google\werkzeug\src\werkzeug\debug\shared\ICON_LICENSE.md`
- `c:\Users\whfl\Desktop\google\werkzeug\src\werkzeug\debug\shared\less.png`
- `c:\Users\whfl\Desktop\google\werkzeug\src\werkzeug\debug\shared\more.png`
- `c:\Users\whfl\Desktop\google\werkzeug\src\werkzeug\debug\shared\style.css`

### `middleware\` — WSGI middleware
- `c:\Users\whfl\Desktop\google\werkzeug\src\werkzeug\middleware\__init__.py`
- `c:\Users\whfl\Desktop\google\werkzeug\src\werkzeug\middleware\dispatcher.py` — `DispatcherMiddleware`.
- `c:\Users\whfl\Desktop\google\werkzeug\src\werkzeug\middleware\http_proxy.py` — `ProxyMiddleware` (dev proxy).
- `c:\Users\whfl\Desktop\google\werkzeug\src\werkzeug\middleware\lint.py` — `LintMiddleware`.
- `c:\Users\whfl\Desktop\google\werkzeug\src\werkzeug\middleware\profiler.py` — `ProfilerMiddleware`.
- `c:\Users\whfl\Desktop\google\werkzeug\src\werkzeug\middleware\proxy_fix.py` — `ProxyFix` (`X-Forwarded-*` headers).
- `c:\Users\whfl\Desktop\google\werkzeug\src\werkzeug\middleware\shared_data.py` — `SharedDataMiddleware`.

### `routing\` — URL routing & matching
- `c:\Users\whfl\Desktop\google\werkzeug\src\werkzeug\routing\__init__.py`
- `c:\Users\whfl\Desktop\google\werkzeug\src\werkzeug\routing\converters.py` — `BaseConverter`, `UnicodeConverter`, `AnyConverter`, `PathConverter`, `IntegerConverter`, `FloatConverter`, `UUIDConverter`.
- `c:\Users\whfl\Desktop\google\werkzeug\src\werkzeug\routing\exceptions.py` — `NoMatch`, `RequestPath`, `RequestAliasRedirect`, `RequestRedirect`, `DuplicateRuleError`, `WebsocketMismatch`.
- `c:\Users\whfl\Desktop\google\werkzeug\src\werkzeug\routing\map.py` — `Map`, `MapAdapter`, `bind_to_request`, redirect URL builders.
- `c:\Users\whfl\Desktop\google\werkzeug\src\werkzeug\routing\matcher.py` — `StateMachineMatcher`.
- `c:\Users\whfl\Desktop\google\werkzeug\src\werkzeug\routing\rules.py` — `Rule`, `RulePart`.

### `sansio\` — I/O-independent HTTP primitives
- `c:\Users\whfl\Desktop\google\werkzeug\src\werkzeug\sansio\__init__.py`
- `c:\Users\whfl\Desktop\google\werkzeug\src\werkzeug\sansio\http.py` — `_is_resource_modified`.
- `c:\Users\whfl\Desktop\google\werkzeug\src\werkzeug\sansio\multipart.py` — `MultipartDecoder`, `MultipartEncoder`, event classes.
- `c:\Users\whfl\Desktop\google\werkzeug\src\werkzeug\sansio\request.py` — Base `Request` (`args`, `full_path`, `cookies`, `host`, `content_length`, URL properties).
- `c:\Users\whfl\Desktop\google\werkzeug\src\werkzeug\sansio\response.py` — Base `Response` (`set_cookie`, `location`, header properties, `_clean_status`).
- `c:\Users\whfl\Desktop\google\werkzeug\src\werkzeug\sansio\utils.py` — `host_is_trusted`, `get_host`, `get_current_url`.

### `wrappers\` — WSGI `Request` / `Response`
- `c:\Users\whfl\Desktop\google\werkzeug\src\werkzeug\wrappers\__init__.py`
- `c:\Users\whfl\Desktop\google\werkzeug\src\werkzeug\wrappers\request.py` — WSGI `Request` (`stream`, `data`, `form`, `files`, `values`, `json`).
- `c:\Users\whfl\Desktop\google\werkzeug\src\werkzeug\wrappers\response.py` — WSGI `Response` (`apply_status`, `apply_conditions`, `apply_range`, `get_wsgi_response`).

---

## 5. `werkzeug\tests\` Test Suite & Fixtures

### Top-level test modules
- `c:\Users\whfl\Desktop\google\werkzeug\tests\conftest.py`
- `c:\Users\whfl\Desktop\google\werkzeug\tests\test_apply_conditions.py`
- `c:\Users\whfl\Desktop\google\werkzeug\tests\test_apply_range.py`
- `c:\Users\whfl\Desktop\google\werkzeug\tests\test_datastructures.py`
- `c:\Users\whfl\Desktop\google\werkzeug\tests\test_debug.py`
- `c:\Users\whfl\Desktop\google\werkzeug\tests\test_exceptions.py`
- `c:\Users\whfl\Desktop\google\werkzeug\tests\test_formparser.py`
- `c:\Users\whfl\Desktop\google\werkzeug\tests\test_http.py`
- `c:\Users\whfl\Desktop\google\werkzeug\tests\test_internal.py`
- `c:\Users\whfl\Desktop\google\werkzeug\tests\test_local.py`
- `c:\Users\whfl\Desktop\google\werkzeug\tests\test_routing.py`
- `c:\Users\whfl\Desktop\google\werkzeug\tests\test_security.py`
- `c:\Users\whfl\Desktop\google\werkzeug\tests\test_send_file.py`
- `c:\Users\whfl\Desktop\google\werkzeug\tests\test_serving.py`
- `c:\Users\whfl\Desktop\google\werkzeug\tests\test_test.py`
- `c:\Users\whfl\Desktop\google\werkzeug\tests\test_urls.py`
- `c:\Users\whfl\Desktop\google\werkzeug\tests\test_utils.py`
- `c:\Users\whfl\Desktop\google\werkzeug\tests\test_wrappers.py`
- `c:\Users\whfl\Desktop\google\werkzeug\tests\test_wsgi.py`

### `middleware\` tests
- `c:\Users\whfl\Desktop\google\werkzeug\tests\middleware\test_dispatcher.py`
- `c:\Users\whfl\Desktop\google\werkzeug\tests\middleware\test_http_proxy.py`
- `c:\Users\whfl\Desktop\google\werkzeug\tests\middleware\test_lint.py`
- `c:\Users\whfl\Desktop\google\werkzeug\tests\middleware\test_profiler.py`
- `c:\Users\whfl\Desktop\google\werkzeug\tests\middleware\test_proxy_fix.py`
- `c:\Users\whfl\Desktop\google\werkzeug\tests\middleware\test_shared_data.py`

### `sansio\` tests
- `c:\Users\whfl\Desktop\google\werkzeug\tests\sansio\__init__.py`
- `c:\Users\whfl\Desktop\google\werkzeug\tests\sansio\test_multipart.py`
- `c:\Users\whfl\Desktop\google\werkzeug\tests\sansio\test_request.py`
- `c:\Users\whfl\Desktop\google\werkzeug\tests\sansio\test_utils.py`

### `live_apps\` test apps
- `c:\Users\whfl\Desktop\google\werkzeug\tests\live_apps\data_app.py`
- `c:\Users\whfl\Desktop\google\werkzeug\tests\live_apps\reloader_app.py`
- `c:\Users\whfl\Desktop\google\werkzeug\tests\live_apps\run.py`
- `c:\Users\whfl\Desktop\google\werkzeug\tests\live_apps\standard_app.py`
- `c:\Users\whfl\Desktop\google\werkzeug\tests\live_apps\streaming_app.py`

### `multipart\` & `res\` fixtures
- `c:\Users\whfl\Desktop\google\werkzeug\tests\multipart\ie7_full_path_request.http`
- `c:\Users\whfl\Desktop\google\werkzeug\tests\multipart\firefox3-2png1txt\{file1.png, file2.png, request.http, text.txt}`
- `c:\Users\whfl\Desktop\google\werkzeug\tests\multipart\firefox3-2pnglongtext\{file1.png, file2.png, request.http, text.txt}`
- `c:\Users\whfl\Desktop\google\werkzeug\tests\multipart\ie6-2png1txt\{file1.png, file2.png, request.http, text.txt}`
- `c:\Users\whfl\Desktop\google\werkzeug\tests\multipart\opera8-2png1txt\{file1.png, file2.png, request.http, text.txt}`
- `c:\Users\whfl\Desktop\google\werkzeug\tests\multipart\webkit3-2png1txt\{file1.png, file2.png, request.http, text.txt}`
- `c:\Users\whfl\Desktop\google\werkzeug\tests\res\index.html`
- `c:\Users\whfl\Desktop\google\werkzeug\tests\res\test.txt`

---

## 6. Artifact & Scratch Files (Outside `c:\Users\whfl\Desktop\google`)

Stored in the conversation data directory `C:\Users\whfl\.gemini\antigravity\brain\532c14e1-3995-4613-a8ae-2a94ee244613\`:

| Path | Purpose |
| --- | --- |
| `werkzeug_5_findings_report.md` | Artifact copy of the 5-findings evidence report. |
| `werkzeug_5_findings_report.md.metadata.json` | Artifact metadata. |
| `scratch\py\` | Portable Python `3.12.8` embeddable runtime downloaded from `python.org`. |
| `scratch\markupsafe\` | Shallow clone of `pallets/markupsafe` (`4e111271b1494995708a9e878a10829b5e10c7ba`) used to import `werkzeug`. |
| `scratch\verify_werkzeug.py` | Initial reproduction script. |
| `scratch\verify_evidence_complete.py` | Full deterministic verification script (SHA-256: `F3256C32A8A2B5B4D99919353F4745A6CE8F0189C990A69631EBA78E535FA35E`). |

---

## 7. Quick Mapping: Findings → Source Files → Test Files

| # | Summary | Source File & Line(s) | Matching Test File |
| - | --- | --- | --- |
| 1 | `dump_cookie()` skips escaping bytes `0x1A`–`0x1F` (`\x19` typo) | `werkzeug\src\werkzeug\http.py:1376-1382` | `werkzeug\tests\test_http.py` |
| 2 | Unhandled `UnicodeDecodeError` / silent drop across 6 `.decode()` sites | `werkzeug\src\werkzeug\http.py:1330`<br>`werkzeug\src\werkzeug\sansio\request.py:219`<br>`werkzeug\src\werkzeug\routing\map.py:438`<br>`werkzeug\src\werkzeug\formparser.py:324`<br>`werkzeug\src\werkzeug\sansio\multipart.py:234`<br>`werkzeug\src\werkzeug\middleware\http_proxy.py:157` | `werkzeug\tests\test_http.py`<br>`werkzeug\tests\test_wrappers.py`<br>`werkzeug\tests\test_routing.py`<br>`werkzeug\tests\test_formparser.py`<br>`werkzeug\tests\sansio\test_multipart.py`<br>`werkzeug\tests\middleware\test_http_proxy.py` |
| 3 | PR `#3383` edge cases (`parse_dict_header` double-unquote, `parse_options_header` empty `*=`, `` `$` `` vs `` `\Z` ``) | `werkzeug\src\werkzeug\http.py:496-508`<br>`werkzeug\src\werkzeug\http.py:517-524`<br>`werkzeug\src\werkzeug\http.py:649-655` | `werkzeug\tests\test_http.py` |
| 4 | `MultipartDecoder` early `\r` flush & trailing-whitespace boundary swallowing | `werkzeug\src\werkzeug\sansio\multipart.py:248-292` | `werkzeug\tests\sansio\test_multipart.py` |
| 5 | `ContentSecurityPolicy.from_header()` ignores `\t` separator | `werkzeug\src\werkzeug\datastructures\csp.py:147-157` | `werkzeug\tests\test_datastructures.py` |

*(Additional checks recorded in `WERKZEUG_FINDINGS_EVIDENCE.md`: `werkzeug\src\werkzeug\middleware\proxy_fix.py:131-176` → `tests\middleware\test_proxy_fix.py`, and `werkzeug\src\werkzeug\security.py:143-217` → `tests\test_security.py`.)*

---

## 8. Installed Tools Referenced

- **Git:** `C:\Program Files\Git\cmd\git.exe` (`2.56.1.windows.2`)
- **GitHub CLI:** `C:\Users\whfl\.gemini\antigravity\bin\gh.cmd` (`2.103.3`)
- **Node.js:** `C:\Program Files\nodejs\node.exe` (`v26.15.1`)
- **Antigravity Desktop:** `C:\Users\whfl\AppData\Local\Programs\Antigravity\Antigravity.exe` (`44.9.1`)
- **Antigravity IDE:** `C:\Users\whfl\AppData\Local\Programs\Antigravity IDE\Antigravity IDE.exe` (`2.10.0`) · CLI: `C:\Users\whfl\AppData\Local\Programs\Antigravity IDE\bin\antigravity-ide.cmd` (`1.107.0`)
- **Portable Python (scratch only):** `C:\Users\whfl\.gemini\antigravity\brain\532c14e1-3995-4613-a8ae-2a94ee244613\scratch\py\python.exe` (`3.12.8`)
