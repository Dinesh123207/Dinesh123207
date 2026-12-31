# `pallets/werkzeug` — Complete Technical Evidence Report (5 Findings)

> **Status & Governance Notice**
> - **Repository state:** Read-only audit. Zero source files were modified in `c:\Users\whfl\Desktop\google\werkzeug` (`git status --short` is empty), and nothing was pushed or submitted to GitHub or Google.
> - **Pallets LLM/AI Policy:** Per `https://palletsprojects.com/contributing/llm-ai`, Pallets prohibits new contributors from submitting LLM/AI-generated issues, comments, PRs, code, or tests, and requires even trusted contributors to personally understand and author every submission. Treat this file as **private research documentation**—do not copy-paste it into Pallets issues or PRs.
> - **Google Patch Rewards Timeline:** Per [Patch Rewards Program Rules](https://bughunters.google.com/about/rules/open-source/patch-rewards-program-rules), raw bug reports are ineligible. Qualifying patches must be merged upstream first and remain un-reverted for **1 to 12 months** before submission at `https://bughunters.google.com/report/patch_rewards`.

---

## 1. Environment & Provenance

| Item | Value |
| --- | --- |
| Target Repository | `pallets/werkzeug` (Tier 1 in [scope.md](file:///c:/Users/whfl/Desktop/google/bughunters/patch-rewards-program/scope.md), *"Popular web frameworks and libraries"*) |
| Local Clone | [werkzeug](file:///c:/Users/whfl/Desktop/google/werkzeug) |
| Audited Commit (`HEAD`) | `8c997aa1b7b7ebdf837be46896f26e1ac5d57ef9` |
| Commit Author / Date | `David Lord <davidism@gmail.com>` · `2026-12-28 17:54:05 -0800` |
| Commit Message | `update \`parse_dict_header\` and \`parse_options_header\` (#3383)` |
| Working Tree Status | Clean (`git status --short` produced empty output) |
| Package Version | `3.2.0.dev` (`pyproject.toml`) |
| Python Runtime | `3.12.8 (tags/v3.12.8:2dc476b, Dec  3 2024, 19:30:04) [MSC v.1942 64 bit (AMD64)]` (portable embeddable zip from `python.org`) |
| Dependency (`markupsafe`) | Shallow clone of `pallets/markupsafe` at `4e111271b1494995708a9e878a10829b5e10c7ba` |
| Verification Script | [verify_evidence_complete.py](file:///C:/Users/whfl/.gemini/antigravity/brain/532c14e1-3995-4613-a8ae-2a94ee244613/scratch/verify_evidence_complete.py) |
| Script SHA-256 | `F3256C32A8A2B5B4D99919353F4745A6CE8F0189C990A69631EBA78E535FA35E` |
| Imported Module Path | `c:\Users\whfl\Desktop\google\werkzeug\src\werkzeug\__init__.py` |
| Date Verified | `2026-12-31` |
| Limitation | Full `pytest` / `mypy` / `ruff` suites were **not** executed (embeddable Python lacks dev dependencies; host `uv` trampoline failed with `os error 5` in sandbox). |

### Historical Commits Referenced
```text
cf0102d6443e936f95b21b69e3deb65028d6fe3b | 2023-03-21 12:46:11 -0700 | refactor parse_cookie and dump_cookie
1e0371aaed0d2e8ec73ca5250848a8e6e0b56470 | 2026-12-01 13:54:40 -0400 | leave invalid bytes encoded in args
5c976d14bf65a1dd57a2e61a3a54ed3ea894bb9e | 2026-12-22 16:35:25 -0800 | Prevent UnicodeDecodeError when null in request.args (#3357)
8c997aa1b7b7ebdf837be46896f26e1ac5d57ef9 | 2026-12-28 17:54:05 -0800 | update `parse_dict_header` and `parse_options_header` (#3383)
77bde3337286c405280bef1870442be7f235393c | 2025-11-13 22:41:55 +0100 | handle chunk across \r\n ending
0f76c353b10afc2f8129aa3684ccc3262516a0c0 | 2026-01-02 10:58:48 -0800 | Correct parsing up to a potential partial boundary (#3081)
1049dd6b2a363e1ef302b4161c340fb8582f627a | 2025-12-23 21:41:44 +0000 | Correct parsing up to a potential partial boundary
```

### Summary Matrix

| # | Finding | Primary File & Lines | Severity / Classification | Related Issue / PR | Runtime Reproduced? |
| - | --- | --- | --- | --- | --- |
| 1 | `dump_cookie()` regex typo (`\x19` vs `\x1f`) leaves `0x1A`–`0x1F` unescaped | [http.py](file:///c:/Users/whfl/Desktop/google/werkzeug/src/werkzeug/http.py#L1376-L1382) | Low (RFC 6265 / control-char escaping) | Origin: `cf0102d6` | Yes (all 33 bytes tested) |
| 2 | Unhandled `UnicodeDecodeError` / silent form drop across 6 sibling `.decode()` sites | [http.py](file:///c:/Users/whfl/Desktop/google/werkzeug/src/werkzeug/http.py#L1330), [sansio/request.py](file:///c:/Users/whfl/Desktop/google/werkzeug/src/werkzeug/sansio/request.py#L219), [map.py](file:///c:/Users/whfl/Desktop/google/werkzeug/src/werkzeug/routing/map.py#L438), [formparser.py](file:///c:/Users/whfl/Desktop/google/werkzeug/src/werkzeug/formparser.py#L324), [multipart.py](file:///c:/Users/whfl/Desktop/google/werkzeug/src/werkzeug/sansio/multipart.py#L234), [http_proxy.py](file:///c:/Users/whfl/Desktop/google/werkzeug/src/werkzeug/middleware/http_proxy.py#L157) | Low (robustness / per-request `500` / silent data loss) | Sibling to PR `#3357` | Yes (all 6 sites tested; `http_proxy.py` via mock `HTTPConnection`) |
| 3 | Regressions in PR `#3383`: double-unquoting in `parse_dict_header`, empty key `*=` in `parse_options_header`, `` `$` `` vs `` `\Z` `` anchor | [http.py](file:///c:/Users/whfl/Desktop/google/werkzeug/src/werkzeug/http.py#L496-L508), [http.py](file:///c:/Users/whfl/Desktop/google/werkzeug/src/werkzeug/http.py#L513-L524), [http.py](file:///c:/Users/whfl/Desktop/google/werkzeug/src/werkzeug/http.py#L649-L655) | Low (parser correctness) | PR `#3383` (`8c997aa1`) | Yes (8 cases + 2 controls) |
| 4 | `MultipartDecoder` flushes `\r` early (1 extra byte) and **swallows entire boundary / merges next part** (2+ trailing whitespace bytes, incl. default 64 KiB `MultiPartParser`) | [multipart.py](file:///c:/Users/whfl/Desktop/google/werkzeug/src/werkzeug/sansio/multipart.py#L248-L292) | Low–Medium (data corruption / boundary swallowing across chunk splits) | Extends open issue `#3285` | Yes (decoder trace, decoy, & default 64 KiB `MultiPartParser`) |
| 5 | `ContentSecurityPolicy.from_header()` ignores `\t` separators | [csp.py](file:///c:/Users/whfl/Desktop/google/werkzeug/src/werkzeug/datastructures/csp.py#L147-L157) | Low (parser correctness) | Origin: `539695f6` / `0005c79e` / `63a800ca` | Yes (tab vs space + `to_header()`) |

---

## 2. Finding 1 — `dump_cookie()` Fails to Escape ASCII Control Bytes `0x1A`–`0x1F` (`\x19` Regex Typo)

### Location & Origin
- [src/werkzeug/http.py:1376–1382](file:///c:/Users/whfl/Desktop/google/werkzeug/src/werkzeug/http.py#L1376-L1382)
- `git blame`:
  ```text
  08221438 1376) _cookie_no_quote_re = re.compile(r"[\w!#$%&'()*+\-./:<=>?@\[\]^`{|}~]*", re.A)
  cf0102d6 1377) _cookie_slash_re = re.compile(rb"[\x00-\x19\",;\\\x7f-\xff]", re.A)
  cf0102d6 1378) _cookie_slash_map = {b'"': b'\\"', b"\\": b"\\\\"}
  cf0102d6 1379) _cookie_slash_map.update(
  cf0102d6 1380)     (v.to_bytes(1, "big"), b"\\%03o" % v)
  cf0102d6 1381)     for v in [*range(0x20), *b",;", *range(0x7F, 256)]
  cf0102d6 1382) )
  ```
- Related header guard: [src/werkzeug/datastructures/headers.py:611–621](file:///c:/Users/whfl/Desktop/google/werkzeug/src/werkzeug/datastructures/headers.py#L611-L621) (`_newline_re = re.compile(r"[\r\n]")`).

### Root Cause
`_cookie_slash_map` explicitly constructs octal escape mappings for every byte in `range(0x20)` (`0x00`–`0x1F`), plus `,`, `;`, and `0x7F`–`0xFF`. However, `_cookie_slash_re` specifies `rb"[\x00-\x19\",;\\\x7f-\xff]"`—stopping at `0x19` (decimal 25) instead of `0x1F` (decimal 31). Because `Headers._str_header_value()` only rejects `\r` (`0x0D`) and `\n` (`0x0A`), raw ASCII control bytes `0x1A` (`SUB`), `0x1B` (`ESC`), `0x1C` (`FS`), `0x1D` (`GS`), `0x1E` (`RS`), and `0x1F` (`US`) pass straight into the emitted `Set-Cookie` HTTP header unescaped.

### Security / Standards Impact
- **Severity:** **Low**. CRLF header splitting is **not** possible through this bug because `0x0A` and `0x0D` are escaped by `dump_cookie()` and rejected by `Headers`.
- Violates RFC 6265 §4.1.1 (which excludes CTLs `0x00`–`0x1F` and `0x7F` from `cookie-octet`) and allows raw ANSI/terminal escape sequences (e.g., `\x1b[31m`) or record/unit separators into `Set-Cookie` headers when an application stores unvalidated strings in a cookie.
- **Bonus observation (low/defense-in-depth):** `dump_cookie()` passes `domain` through `encode("idna").decode("ascii")` ([http.py:1461–1462](file:///c:/Users/whfl/Desktop/google/werkzeug/src/werkzeug/http.py#L1461-L1462)), and Python's `idna` codec does not reject `;` (see output below). Only relevant if an application passes untrusted input into `domain`.

### Verbatim Runtime Evidence (`verify_evidence_complete.py`)
```text
=== FINDING 1: dump_cookie() control-char escaping (0x00..0x1F, 0x7F) ===
Escaped bytes (27): ['0x00', '0x01', '0x02', '0x03', '0x04', '0x05', '0x06', '0x07', '0x08', '0x09', '0x0a', '0x0b', '0x0c', '0x0d', '0x0e', '0x0f', '0x10', '0x11', '0x12', '0x13', '0x14', '0x15', '0x16', '0x17', '0x18', '0x19', '0x7f']
Unescaped bytes (6):
  0x1a -> 'a="\x1a"'
  0x1b -> 'a="\x1b"'
  0x1c -> 'a="\x1c"'
  0x1d -> 'a="\x1d"'
  0x1e -> 'a="\x1e"'
  0x1f -> 'a="\x1f"'
Headers.add('Set-Cookie', 'a="\x1b[31m"') -> 'a="\x1b[31m"'
Headers.add('Set-Cookie', 'a=\r') check (control):
  RAISED ValueError: Header values must not contain newline characters.
dump_cookie('a', 'b', domain='example.com;evil', path=None) -> 'a=b; Domain=example.com;evil'
```

### Proposed Minimal Fix & Test *(Not Applied / Not Run Under `pytest`)*
```diff
-_cookie_slash_re = re.compile(rb"[\x00-\x19\",;\\\x7f-\xff]", re.A)
+_cookie_slash_re = re.compile(rb"[\x00-\x1f\",;\\\x7f-\xff]", re.A)
```
Suggested test in `tests/test_http.py`: verify for every `b` in `[*range(0x20), 0x7F]` that `chr(b)` does not appear verbatim in `http.dump_cookie("a", chr(b), path=None)` and that `http.parse_cookie(val)["a"] == chr(b)`.

---

## 3. Finding 2 — Unhandled `UnicodeDecodeError` and Silent Form Drops on Invalid Raw UTF-8 Bytes

### Context (Direct Sibling to PR `#3357`)
Commit `5c976d14` (PR `#3357`, merged `2026-12-22`, author commit `1e0371aa`) fixed `request.args` in [src/werkzeug/sansio/request.py:165–171](file:///c:/Users/whfl/Desktop/google/werkzeug/src/werkzeug/sansio/request.py#L165-L171) by changing:
```diff
-            self.query_string.decode(),
+            # handle invalid raw bytes
+            self.query_string.decode(errors="werkzeug.url_quote"),
             keep_blank_values=True,
+            # handle invalid percent encoded bytes
             errors="werkzeug.url_quote",
```
A codebase-wide scan for `.decode(` found **6 sibling untrusted-input decode sites** still calling strict UTF-8 `.decode()` with no error handler.

### Exact Locations & `git blame`
```text
# 1. src/werkzeug/http.py:1328-1331 (parse_cookie, called by Request.cookies)
cf0102d6 1328)     if cookie:
c2bc20f6 1329)         # Browsers will double-encode Unicode as UTF-8 then Latin-1.
cf0102d6 1330)         cookie = cookie.encode("latin1").decode()
cf0102d6 1331)

# 2. src/werkzeug/sansio/request.py:216-220 (Request.full_path)
3bc4bd09 216)     @cached_property
3bc4bd09 217)     def full_path(self) -> str:
3bc4bd09 218)         """Requested path, including the query string."""
6d4de9e0 219)         return f"{self.path}?{self.query_string.decode()}"

# 3. src/werkzeug/routing/map.py:436-439 (Map.bind_to_request)
0743179b 436)             script_name=request.root_path,
0743179b 437)             path_info=request.path,
0743179b 438)             query_args=request.query_string.decode(),
88125bee 439)         )

# 4. src/werkzeug/formparser.py:323-327 (_FormDataParser._parse_urlencoded)
a2f29de1 323)         items = parse_qsl(
a2f29de1 324)             stream.read().decode(),
a2f29de1 325)             keep_blank_values=True,
a2f29de1 326)             errors="werkzeug.url_quote",
a2f29de1 327)         )

# 5. src/werkzeug/sansio/multipart.py:233-236 (MultipartDecoder._parse_headers)
72e49272 233)             if line != b"":
72e49272 234)                 name, _, value = line.decode().partition(":")
cc717a99 235)                 headers.append((name.strip(" \t"), value.strip(" \t")))
cbb446fd 236)         return Headers(headers)

# 6. src/werkzeug/middleware/http_proxy.py:156-157 (ProxyMiddleware, dev-only)
f359a67e 156)                 if request.query_string:
f359a67e 157)                     remote_url = f"{remote_url}?{request.query_string.decode()}"
```
*(Note: Inside `parse_cookie()` itself, line `1369` already uses `.decode(errors="replace")` for quoted octal escapes, and `_FormDataParser.parse()` catches `ValueError`—which includes `UnicodeDecodeError`—at [formparser.py:275](file:///c:/Users/whfl/Desktop/google/werkzeug/src/werkzeug/formparser.py#L275), causing silent loss of valid sibling fields when `silent=True`.)*

### Security / Robustness Impact
- **Severity:** **Low** (same class as PR `#3357`, which was handled as a normal public bug/PR).
- Any unauthenticated client sending a single invalid UTF-8 byte (`0x80`–`0xFF`) in `Cookie` or `QUERY_STRING` triggers an unhandled `UnicodeDecodeError` (HTTP `500`) whenever an application accesses `request.cookies`, `request.full_path`, `Map.bind_to_request()`, or `ProxyMiddleware`.
- Sending one invalid byte in a URL-encoded form body (`a=\xff&b=ok`) or in a single multipart part header (`X-Test: \xff`) silently discards **all** form fields (returning `{}`) under the default `silent=True`, or raises `UnicodeDecodeError` when `silent=False` / calling `MultipartDecoder` directly.

### Verbatim Runtime Evidence (`verify_evidence_complete.py`)
```text
=== FINDING 2: Unhandled UnicodeDecodeError / silent drop on invalid UTF-8 ===
Control (PR #3357 fixed) request.args:
  dict(req.args) -> {'a': '%FF', 'b': 'ok'}
  [RAISED] http.parse_cookie('s=\xff') -> UnicodeDecodeError: 'utf-8' codec can't decode byte 0xff in position 2: invalid start byte (at \http.py:1330)
  [RAISED] Request.cookies (Cookie: s=\xff) -> UnicodeDecodeError: 'utf-8' codec can't decode byte 0xff in position 2: invalid start byte (at \http.py:1330)
  [RAISED] Request.full_path (QUERY_STRING='a=\xff') -> UnicodeDecodeError: 'utf-8' codec can't decode byte 0xff in position 2: invalid start byte (at \sansio\request.py:219)
  [RAISED] Map.bind_to_request (QUERY_STRING='a=\xff') -> UnicodeDecodeError: 'utf-8' codec can't decode byte 0xff in position 2: invalid start byte (at \routing\map.py:438)
  [RESULT] Request.form urlencoded silent=True (b'a=\xff&b=ok') -> {}
  [RAISED] _FormDataParser(silent=False)._parse_urlencoded (b'a=\xff') -> UnicodeDecodeError: 'utf-8' codec can't decode byte 0xff in position 2: invalid start byte (at \formparser.py:324)
  [RAISED] MultipartDecoder._parse_headers (X-Test: \xff) -> UnicodeDecodeError: 'utf-8' codec can't decode byte 0xff in position 8: invalid start byte (at \sansio\multipart.py:234)
  [RESULT] Request.form multipart silent=True (X-Test: \xff) -> {}
  Note: http_proxy.py:157 (ProxyMiddleware) invokes request.query_string.decode() inside a live HTTPConnection; testing with a local mock HTTPConnection:
  [RAISED] ProxyMiddleware QUERY_STRING='a=\xff' -> UnicodeDecodeError: 'utf-8' codec can't decode byte 0xff in position 2: invalid start byte (at \middleware\http_proxy.py:157)
```

### Proposed Approach *(Confirm Error-Handling Policy With Maintainers Before Applying)*
- `Request.full_path`, `Map.bind_to_request`, `ProxyMiddleware`: `query_string.decode(errors="werkzeug.url_quote")` (matches PR `#3357`).
- `_FormDataParser._parse_urlencoded`: `stream.read().decode(errors="werkzeug.url_quote")` (matches `parse_qsl(..., errors="werkzeug.url_quote")` right next to it).
- `http.parse_cookie`: `cookie.encode("latin1").decode(errors="replace")` (matches line `1369` inside `parse_cookie`), or per-cookie error handling if desired.
- `MultipartDecoder._parse_headers`: confirm whether `errors="replace"` or `latin1` is preferred over raising `ValueError`.

---

## 4. Finding 3 — Three Edge-Case Regressions/Inconsistencies in PR `#3383` (`8c997aa1`)

### Exact Locations & `git blame`
1. **Double-unquoting in `parse_dict_header()`** — [src/werkzeug/http.py:496–508](file:///c:/Users/whfl/Desktop/google/werkzeug/src/werkzeug/http.py#L496-L508):
   ```text
   5fd5000b 496)         if has_encoding:
   1ef4c26e 497)             if (m_encoding := _encoded_value_re.match(value)) is not None:
   1ef4c26e 498)                 seen_encoded.add(key)
   1ef4c26e 499)                 value = unquote(
   1ef4c26e 500)                     m_encoding.group(2),
   1ef4c26e 501)                     encoding=m_encoding.group(1).lower(),
   1ef4c26e 502)                     errors="werkzeug.url_quote",
   1ef4c26e 503)                 )
   1ef4c26e 504)             else:
   1ef4c26e 505)                 continue
   dbdc9621 506)
   795f4eaf 507)         result[key] = unquote_header_value(value)
   dbdc9621 508)
   ```
2. **End-of-string regex anchor `` `$` `` instead of `` `\Z` ``** — [src/werkzeug/http.py:517–524](file:///c:/Users/whfl/Desktop/google/werkzeug/src/werkzeug/http.py#L517-L524):
   ```text
   5fd5000b 517) _encoded_value_re = re.compile(
   92474c5a 518)     r"""
   1ef4c26e 519)     (ascii|us-ascii|utf-8|iso-8859-1)'  # charset part
   92474c5a 520)     [\w!#$%&*+\-.^`|~]*'  # don't care about language part, usually empty
   c724fcf5 521)     ([\w!#$%&'*+\-.^`|~]+)$  # one or more token chars with percent encoding
   92474c5a 522)     """,
   1ef4c26e 523)     re.ASCII | re.IGNORECASE | re.VERBOSE,
   92474c5a 524) )
   ```
3. **Missing empty-key guard after stripping `*` in `parse_options_header()`** — [src/werkzeug/http.py:649–655](file:///c:/Users/whfl/Desktop/google/werkzeug/src/werkzeug/http.py#L649-L655):
   ```text
   3a893d27 649)     for pk, pv in parts:
   9a03dbdf 650)         if has_encoding := pk.endswith("*"):
   9a03dbdf 651)             pk = pk[:-1]
   9a03dbdf 652)
   9a03dbdf 653)         # Ignore duplicate key, but prefer encoded.
   9a03dbdf 654)         if pk in options and (not has_encoding or pk in seen_encoded):
   9a03dbdf 655)             continue
   ```
   *(Contrast: `parse_dict_header()` checks `if not key: continue` right after `key = key[:-1]`, and `parse_options_header()` keeps `unquote_header_value()` inside its `else:` branch.)*

### Impact
- **Severity:** **Low** (parser correctness & inconsistency between `parse_dict_header` and `parse_options_header` introduced in `8c997aa1`, merged `2026-12-28`).
  - `parse_dict_header()` strips surrounding literal double quotes and backslash escapes from percent-decoded RFC 8187 values (`%22a%5Cb%22` → `'ab'` instead of `'"a\\b"'`).
  - `parse_options_header()` accepts `*=` as an empty option key `''` (`{'': 'abc'}`).
  - `_encoded_value_re` accepts a trailing `\n` in Python because `` `$` `` matches before a final newline.

### Verbatim Runtime Evidence (`verify_evidence_complete.py`)
```text
=== FINDING 3: PR #3383 edge cases (8c997aa1) ===
  [RESULT] parse_dict_header("a*=utf-8''%22foo%22") -> {'a': 'foo'}
  [RESULT] parse_dict_header("a*=utf-8''%22a%5Cb%22") -> {'a': 'ab'}
  [RESULT] parse_options_header("text/html; a*=utf-8''%22foo%22") -> ('text/html', {'a': '"foo"'})
  [RESULT] parse_options_header("text/html; a*=utf-8''%22a%5Cb%22") -> ('text/html', {'a': '"a\\b"'})
  [RESULT] parse_options_header("text/html; *=utf-8''abc") -> ('text/html', {'': 'abc'})
  [RESULT] parse_dict_header("*=utf-8''abc") -> {}
  [RESULT] parse_options_header("text/html; a*=utf-8''abc\n") -> ('text/html', {'a': 'abc'})
  [RESULT] parse_dict_header("a*=utf-8''abc\n") -> {'a': 'abc'}
  [RESULT] control: parse_dict_header('a="foo", a*=utf-8\'\'bar') -> {'a': 'bar'}
  [RESULT] control: parse_options_header('text/html; a="foo"; a*=utf-8\'\'bar') -> ('text/html', {'a': 'bar'})
```

### Proposed Minimal Fix *(Not Applied / Not Run Under `pytest`)*
1. In `parse_dict_header()` (lines `506–507`): apply `unquote_header_value(value)` only in the `else:` branch of `if has_encoding:`.
2. In `parse_options_header()` (line `651`): add `if not pk: continue` immediately after `pk = pk[:-1]`.
3. In `_encoded_value_re` (line `521`): replace trailing `` `$` `` with `` `\Z` `` (or switch `.match` to `.fullmatch`).

---

## 5. Finding 4 — `MultipartDecoder` Boundary Confusion: Early `\r` Flush & Full Boundary Swallowing on Split Trailing Whitespace (Extends Issue `#3285`)

### Location & `git blame`
- [src/werkzeug/sansio/multipart.py:248–292](file:///c:/Users/whfl/Desktop/google/werkzeug/src/werkzeug/sansio/multipart.py#L248-L292)
- Originating commits for `_last_partial_boundary_index`:
  ```text
  1049dd6b 248)         if self.buffer.find(b"--" + self.boundary) == -1:
  ...
  06f33b24 265)                 data_end = del_index = (
  06f33b24 266)                     self._last_partial_boundary_index(data[data_start:]) + data_start
  06f33b24 267)                 )
  ...
  1049dd6b 277)         complete_boundary_index = len(data) - len(b"\r\n--" + self.boundary)
  1049dd6b 278)         try:
  1049dd6b 279)             last_nl = data.rindex(b"\n")
  1049dd6b 280)         except ValueError:
  1049dd6b 281)             last_nl = len(data)
  1049dd6b 282)         else:
  1049dd6b 283)             if last_nl < complete_boundary_index:
  1049dd6b 284)                 last_nl = len(data)
  1049dd6b 285)         try:
  1049dd6b 286)             last_cr = data.rindex(b"\r")
  1049dd6b 287)         except ValueError:
  1049dd6b 288)             last_cr = len(data)
  1049dd6b 289)         else:
  1049dd6b 290)             if last_cr < complete_boundary_index:
  1049dd6b 291)                 last_cr = len(data)
  1049dd6b 292)         return min(last_nl, last_cr)
  ```
- Existing open issue `#3285` reported the 1-byte stray `\r` symptom (linking it to `#3081` / `0f76c353` removing the trailing-`\r` guard added by `77bde333`).

### Root Cause
In `_parse_data()`, when `self.buffer.find(b"--" + self.boundary)` succeeds (`!= -1`) but `self.boundary_re.search(data)` returns `None`, `_last_partial_boundary_index()` computes:
```python
complete_boundary_index = len(data) - len(b"\r\n--" + self.boundary)
```
That assumes a partial boundary cannot be longer than `len(b"\r\n--" + self.boundary)` bytes. In reality, RFC 2046 allows optional closing `--` and horizontal whitespace (`[^\S\n\r]*`) after the boundary before the trailing line break:
- **1 extra byte** (e.g., `b"\r\n--WZBOUND-"`): `complete_boundary_index` shifts to `1`, so `last_cr` (`0 < 1`) is discarded and `min(last_nl=1, last_cr=len) = 1`, flushing `b"\r"` into `Data` immediately (see trace `4b` below).
- **2+ extra bytes** (e.g., `b"\r\n--WZBOUND  "`): `complete_boundary_index` shifts past **both** `\r` and `\n`, so **both** `last_cr` and `last_nl` are discarded and `min(len, len) = len(data)`. The entire `b"\r\n--WZBOUND  "` delimiter is flushed as ordinary field data, causing the **entire subsequent boundary and part (`b`) to disappear and merge into field `a`**—even with the **default 64 KiB `MultiPartParser()` buffer size** (see `4d` and `4e` below).

### Security / Robustness Impact
- **Severity:** **Low–Medium**. Unlike a single stray `\r`, the 2+ trailing-whitespace split causes **silent cross-part boundary swallowing** through the public `MultiPartParser.parse()` API at default `buffer_size=65536`: a valid RFC 2046 multipart upload splits field `b` away from `form.keys()` and concatenates field `b`'s raw headers and payload into `form['a']`.
- Because `ws-boundary whole` parses cleanly into `{'a': 'hello', 'b': 'world'}`, any chunking difference (network packet framing or upload size aligned near `65536` bytes) changes the parsed field structure—potentially causing parser-differential mismatches between an upstream proxy/WAF that sees two fields and a Werkzeug/Flask backend that sees one merged field.
- Note: a single trailing-`\r` guard (as suggested in `#3285`) fixes **only** `4a`/`4b` and does **not** fix `4c`/`4d`/`4e`/`4f`.

### Verbatim Runtime Evidence (`verify_evidence_complete.py`)
```text
=== FINDING 4: MultipartDecoder partial boundary (#3285 + whitespace boundary swallowing) ===
  4a. Issue #3285 empty field:
    whole events:  [Preamble(data=b''), Field(name='a', headers=Headers([('Content-Disposition', 'form-data; name="a"')])), Data(data=b'', more_data=False), Epilogue(data=b'')]
    1-byte events: [Preamble(data=b''), Field(name='a', headers=Headers([('Content-Disposition', 'form-data; name="a"')])), Data(data=b'', more_data=True), Data(data=b'\r', more_data=True), Data(data=b'', more_data=False), Epilogue(data=b'\r\n')]
  4b. Step-by-step flush on closing-dash split:
    after chunk[0]=b'--WZBOUND\r\nContent-Disposition: form-data; name="a"\r\n\r\n' -> event=Preamble(data=b''), remaining_buf=b'Content-Disposition: form-data; name="a"\r\n\r\n', state=PART
    after chunk[1]=b'\r\n--WZBOUND' -> event=Field(name='a', headers=Headers([('Content-Disposition', 'form-data; name="a"')])), remaining_buf=b'\r\n\r\n--WZBOUND', state=DATA_START
    after chunk[2]=b'-' -> event=Data(data=b'\r', more_data=True), remaining_buf=b'\n--WZBOUND-', state=DATA
    after chunk[3]=b'-\r\n' -> event=Data(data=b'', more_data=False), remaining_buf=b'', state=EPILOGUE
  4c. Trailing horizontal whitespace boundary split (2 spaces):
    whole events: [Preamble(data=b''), Field(name='a', headers=Headers([('Content-Disposition', 'form-data; name="a"')])), Data(data=b'hello', more_data=False), Field(name='b', headers=Headers([('Content-Disposition', 'form-data; name="b"')])), Data(data=b'world', more_data=False), Epilogue(data=b'')]
    split events: [Preamble(data=b''), Field(name='a', headers=Headers([('Content-Disposition', 'form-data; name="a"')])), Data(data=b'hello\r\n--WZBOUND  ', more_data=True), Data(data=b'\r\nContent-Disposition: form-data; name="b"\r\n\r\nworld', more_data=False), Epilogue(data=b'')]
  4d. Same whitespace split via public MultiPartParser.parse() (buffer_size=len(p1)):
    whole MultiPartParser form: {'a': 'hello', 'b': 'world'}
    split MultiPartParser form: {'a': 'hello\r\n--WZBOUND  \r\nContent-Disposition: form-data; name="b"\r\n\r\nworld'}
  4e. MultiPartParser.parse() with DEFAULT buffer_size=65536 (padding positions split after 2 spaces):
    default 64KiB buffer keys: ['a']
    'b' present as separate field: False
    tail of form['a'] (last 90 bytes): 'xxxxxxxxxxxxxxxxxxxxxxxxxx\r\n--WZBOUND  \r\nContent-Disposition: form-data; name="b"\r\n\r\nworld'
  4f. Decoy occurrence followed by valid trailing-whitespace boundary:
    decoy whole events: [Preamble(data=b''), Field(name='a', headers=Headers([('Content-Disposition', 'form-data; name="a"')])), Data(data=b'hi--WZBOUNDxyz', more_data=False), Field(name='b', headers=Headers([('Content-Disposition', 'form-data; name="b"')])), Data(data=b'world', more_data=False), Epilogue(data=b'')]
    decoy split events: [Preamble(data=b''), Field(name='a', headers=Headers([('Content-Disposition', 'form-data; name="a"')])), Data(data=b'hi--WZBOUNDxyz\r\n--WZBOUND  ', more_data=True), Data(data=b'\r\nContent-Disposition: form-data; name="b"\r\n\r\nworld', more_data=False), Epilogue(data=b'')]
```

### Proposed Fix Design *(Not Applied / Not Run Under `pytest`)*
In the `else:` branch where `self.buffer.find(b"--" + self.boundary) != -1` and `self.boundary_re.search(data)` is `None`:
1. Scan from the end (`rfind(b"--" + self.boundary)`) inside `data[data_start:]` so a decoy earlier in the buffer cannot mask a real trailing boundary candidate.
2. If the candidate is preceded by a line break (`\r\n`, `\r`, or `\n`) and everything after `b"--" + self.boundary` up to the end of `data` matches a valid partial boundary suffix (`rb"(?:--|-)?[^\S\n\r]*"`, using `\Z` or `fullmatch`), hold back starting at that line break (do not flush past it).
3. Otherwise fall back to `_last_partial_boundary_index(data[data_start:]) + data_start`.
4. Confirm memory bounds remain enforced by `max_form_memory_size` (also worth checking unbounded trailing spaces when `max_form_memory_size=None`).
5. Add regression tests covering: 1-byte splits, `\r\n--BOUND-` split, 2+ trailing-space/tab boundary split (with default `65536`-byte alignment), and decoy `--BOUNDxyz` before a real split boundary.

---

## 6. Finding 5 — `ContentSecurityPolicy.from_header()` Ignores Tab (`\t`) Separators

### Location & `git blame`
- [src/werkzeug/datastructures/csp.py:147–157](file:///c:/Users/whfl/Desktop/google/werkzeug/src/werkzeug/datastructures/csp.py#L147-L157):
  ```text
  539695f6 147)         for policy in value.split(";"):
  0005c79e 148)             policy = policy.strip(" \t")
  539695f6 149)
  539695f6 150)             # Ignore badly formatted policies (no space)
  539695f6 151)             if " " in policy:
  63a800ca 152)                 directive, _, value = policy.partition(" ")
  0005c79e 153)                 items.append((directive.strip(" \t"), value.strip(" \t")))
  63a800ca 154)             else:
  63a800ca 155)                 items.append((policy, None))
  539695f6 156)
  539695f6 157)         return cls(items)
  ```

### Root Cause & Impact
- **Severity:** **Low** (parser correctness).
- Line `148` strips `" \t"` around each policy directive, yet lines `151–152` only recognize `" "` as the delimiter between directive name and value. When `\t` separates them (valid ASCII whitespace per CSP Level 3), the entire `"script-src\t'self'"` string becomes a boolean directive with value `None`, and `csp.script_src` returns `None`.

### Verbatim Runtime Evidence (`verify_evidence_complete.py`)
```text
=== FINDING 5: ContentSecurityPolicy.from_header() tab separator ===
  tab   dict:       {"script-src\t'self'": None, 'img-src\thttps:': None}
  tab   script_src: None
  tab   to_header:  "script-src\t'self'; img-src\thttps:"
  space dict:       {'script-src': "'self'", 'img-src': 'https:'}
  space script_src: "'self'"
  space to_header:  "script-src 'self'; img-src https:"
```

### Proposed Minimal Fix *(Not Applied / Not Run Under `pytest`)*
Split on the first run of ASCII space/tab (e.g., `parts = re.split(r"[ \t]+", policy, maxsplit=1)`), storing `(parts[0], parts[1])` when `len(parts) == 2` and `(policy, None)` otherwise (skipping empty `policy` if desired). Add unit tests with `\t` and mixed `" \t"` separators.

---

## 7. Additional Verification & Negative Controls

The same run also checked `ProxyFix` and `safe_join()` (not counted among the 5 primary findings):

```text
=== ADDITIONAL CHECKS (ProxyFix & safe_join controls) ===
  ProxyFix(x_proto=1, x_port=1) proto=javascript, port=443@evil.com -> {'scheme': 'javascript', 'http_host': 'localhost:443@evil.com', 'host': '', 'url_root': 'javascript:/'}
  safe_join('base', 'CON') -> None
  safe_join('base', 'CON.txt') -> None
  safe_join('base', 'CON:stream') -> None
  safe_join('base', 'CON :stream') -> None
  safe_join('base', 'NUL::$DATA') -> None
  safe_join('base', 'a/b/LPT1.txt') -> None
  safe_join('base', 'C:foo') -> 'base/C:foo'
  safe_join('base', '..\\x') -> None
```

- **`ProxyFix`** ([proxy_fix.py:131–176](file:///c:/Users/whfl/Desktop/google/werkzeug/src/werkzeug/middleware/proxy_fix.py#L131-L176)): `host_is_trusted()` rejected `'localhost:443@evil.com'` (`host=''`), while `X-Forwarded-Proto: javascript` passed straight into `scheme` and `url_root` (only reachable when a trusted proxy forwards client-controlled `X-Forwarded-Proto`). Docstrings at lines `45–47` and `133` are also stale.
- **`safe_join()`** ([security.py:143–217](file:///c:/Users/whfl/Desktop/google/werkzeug/src/werkzeug/security.py#L143-L217)): blocked every Windows device-name, ADS, and traversal test case checked (`C:foo` stayed relative under `base/C:foo`). Three prior medium-severity Windows device-name advisories (`GHSA-g6x2-hccm-hh4m`, `GHSA-29vq-49wr-vm6x`, `GHSA-87hc-h4r5-73f7`) are already patched in `3.1.4`–`3.1.9`.

---

## 8. Reproduction Command

Run the exact verification script locally in PowerShell (requires Python `>=3.11` with `markupsafe` installed, or `uv run` inside `werkzeug`):

```powershell
& 'C:\Users\whfl\.gemini\antigravity\brain\532c14e1-3995-4613-a8ae-2a94ee244613\scratch\py\python.exe' `
  'C:\Users\whfl\.gemini\antigravity\brain\532c14e1-3995-4613-a8ae-2a94ee244613\scratch\verify_evidence_complete.py'
```

Expected script SHA-256: `F3256C32A8A2B5B4D99919353F4745A6CE8F0189C990A69631EBA78E535FA35E`.

---

## 9. Upstream & Google Patch Rewards Reference

- **Upstream (Pallets):**
  - Contributing guide: `https://palletsprojects.com/contributing/`
  - LLM/AI policy: `https://palletsprojects.com/contributing/llm-ai`
  - Public issue tracker: `https://github.com/pallets/werkzeug/issues` (open issue `#3285` relates directly to Finding 4)
- **Google Patch Rewards Program:**
  - Portal (web form, **after** upstream merge + 1 full month un-reverted, `< 12` months old): `https://bughunters.google.com/report/patch_rewards`
  - Tier 1 base categories (panel discretion; Python hardening fixes, not C/C++/Rust memory-safety migrations): S3 \$500, S2 \$2,000, S1 \$7,500, S0 \$15,000. Batching related commits into one submission is encouraged (limit: 3 submissions/month/person).
  - Note: Finding 4 (`MultiPartParser` boundary swallowing) and Finding 2 (systematic `UnicodeDecodeError` hardening across parsers) carry the strongest security-hardening signal if accepted upstream.
