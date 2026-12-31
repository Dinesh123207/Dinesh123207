import io
import sys
import traceback

sys.path.insert(0, r"C:\Users\whfl\.gemini\antigravity\brain\532c14e1-3995-4613-a8ae-2a94ee244613\scratch\markupsafe\src")
sys.path.insert(0, r"c:\Users\whfl\Desktop\google\werkzeug\src")

import werkzeug
from werkzeug import http, wrappers
from werkzeug.datastructures import ContentSecurityPolicy, Headers
from werkzeug.formparser import MultiPartParser, _FormDataParser
from werkzeug.middleware.http_proxy import ProxyMiddleware
from werkzeug.middleware.proxy_fix import ProxyFix
from werkzeug.routing import Map, Rule
from werkzeug.sansio.multipart import Data, Epilogue, Field, MultipartDecoder
from werkzeug.security import safe_join
from werkzeug.test import Client

print(f"Python: {sys.version}")
print(f"Werkzeug module path: {werkzeug.__file__}")

print("\n=== FINDING 1: dump_cookie() control-char escaping (0x00..0x1F, 0x7F) ===")
escaped = []
unescaped = []
for b in [*range(0x20), 0x7F]:
    ch = chr(b)
    rv = http.dump_cookie("a", ch, path=None)
    if ch in rv:
        unescaped.append((f"0x{b:02x}", rv))
    else:
        escaped.append(f"0x{b:02x}")
print(f"Escaped bytes ({len(escaped)}): {escaped}")
print(f"Unescaped bytes ({len(unescaped)}):")
for hx, rv in unescaped:
    print(f"  {hx} -> {rv!r}")
rv_esc = http.dump_cookie("a", "\x1b[31m", path=None)
h = Headers()
h.add("Set-Cookie", rv_esc)
print(f"Headers.add('Set-Cookie', {rv_esc!r}) -> {h.get('Set-Cookie')!r}")
print(f"Headers.add('Set-Cookie', 'a=\\r') check (control):")
try:
    h.add("Set-Cookie", "a=x\ry")
    print("  ACCEPTED")
except Exception as e:
    print(f"  RAISED {type(e).__name__}: {e}")
print(f"dump_cookie('a', 'b', domain='example.com;evil', path=None) -> {http.dump_cookie('a', 'b', domain='example.com;evil', path=None)!r}")

print("\n=== FINDING 2: Unhandled UnicodeDecodeError / silent drop on invalid UTF-8 ===")
print("Control (PR #3357 fixed) request.args:")
req_args = wrappers.Request.from_values(environ_overrides={"QUERY_STRING": "a=\xff&b=ok"})
print(f"  dict(req.args) -> {dict(req_args.args)!r}")

cases_f2 = [
    ("http.parse_cookie('s=\\xff')", lambda: http.parse_cookie("s=\xff")),
    ("Request.cookies (Cookie: s=\\xff)", lambda: dict(wrappers.Request.from_values(headers={"Cookie": "s=\xff"}).cookies)),
    ("Request.full_path (QUERY_STRING='a=\\xff')", lambda: wrappers.Request.from_values(environ_overrides={"QUERY_STRING": "a=\xff"}).full_path),
    ("Map.bind_to_request (QUERY_STRING='a=\\xff')", lambda: Map([Rule("/")]).bind_to_request(wrappers.Request.from_values(environ_overrides={"QUERY_STRING": "a=\xff"}))),
    ("Request.form urlencoded silent=True (b'a=\\xff&b=ok')", lambda: dict(wrappers.Request.from_values(method="POST", content_type="application/x-www-form-urlencoded", data=b"a=\xff&b=ok").form)),
    ("_FormDataParser(silent=False)._parse_urlencoded (b'a=\\xff')", lambda: _FormDataParser(silent=False)._parse_urlencoded(io.BytesIO(b"a=\xff"), "application/x-www-form-urlencoded", 4, {})),
    ("MultipartDecoder._parse_headers (X-Test: \\xff)", lambda: list(_iter_mp(b'--B\r\nContent-Disposition: form-data; name="a"\r\nX-Test: \xff\r\n\r\nhi\r\n--B--\r\n', b"B"))),
    ("Request.form multipart silent=True (X-Test: \\xff)", lambda: dict(wrappers.Request.from_values(method="POST", content_type="multipart/form-data; boundary=B", data=b'--B\r\nContent-Disposition: form-data; name="a"\r\nX-Test: \xff\r\n\r\nhi\r\n--B--\r\n').form)),
]


def _iter_mp(body, boundary):
    dec = MultipartDecoder(boundary)
    dec.receive_data(body)
    dec.receive_data(None)
    while True:
        ev = dec.next_event()
        yield ev
        if isinstance(ev, Epilogue):
            break


for label, fn in cases_f2:
    try:
        print(f"  [RESULT] {label} -> {fn()!r}")
    except Exception as e:
        tb_last = traceback.extract_tb(e.__traceback__)[-1]
        print(f"  [RAISED] {label} -> {type(e).__name__}: {e} (at {tb_last.filename.split('werkzeug')[-1]}:{tb_last.lineno})")

print("  Note: http_proxy.py:157 (ProxyMiddleware) invokes request.query_string.decode() inside a live HTTPConnection; testing with a local mock HTTPConnection:")
import unittest.mock as mock
with mock.patch("http.client.HTTPConnection") as mconn:
    pm = ProxyMiddleware(lambda e, s: (s("200 OK", []), [b"app"])[1], {"/p/": {"target": "http://127.0.0.1:9999"}})
    try:
        Client(pm).get("/p/test", environ_overrides={"QUERY_STRING": "a=\xff"})
        print("  [RESULT] ProxyMiddleware QUERY_STRING='a=\\xff' -> no exception")
    except Exception as e:
        tb_last = traceback.extract_tb(e.__traceback__)[-1]
        print(f"  [RAISED] ProxyMiddleware QUERY_STRING='a=\\xff' -> {type(e).__name__}: {e} (at {tb_last.filename.split('werkzeug')[-1]}:{tb_last.lineno})")

print("\n=== FINDING 3: PR #3383 edge cases (8c997aa1) ===")
f3_cases = [
    ("parse_dict_header(\"a*=utf-8''%22foo%22\")", lambda: http.parse_dict_header("a*=utf-8''%22foo%22")),
    ("parse_dict_header(\"a*=utf-8''%22a%5Cb%22\")", lambda: http.parse_dict_header("a*=utf-8''%22a%5Cb%22")),
    ("parse_options_header(\"text/html; a*=utf-8''%22foo%22\")", lambda: http.parse_options_header("text/html; a*=utf-8''%22foo%22")),
    ("parse_options_header(\"text/html; a*=utf-8''%22a%5Cb%22\")", lambda: http.parse_options_header("text/html; a*=utf-8''%22a%5Cb%22")),
    ("parse_options_header(\"text/html; *=utf-8''abc\")", lambda: http.parse_options_header("text/html; *=utf-8''abc")),
    ("parse_dict_header(\"*=utf-8''abc\")", lambda: http.parse_dict_header("*=utf-8''abc")),
    ("parse_options_header(\"text/html; a*=utf-8''abc\\n\")", lambda: http.parse_options_header("text/html; a*=utf-8''abc\n")),
    ("parse_dict_header(\"a*=utf-8''abc\\n\")", lambda: http.parse_dict_header("a*=utf-8''abc\n")),
    ("control: parse_dict_header('a=\"foo\", a*=utf-8\\'\\'bar')", lambda: http.parse_dict_header("a=\"foo\", a*=utf-8''bar")),
    ("control: parse_options_header('text/html; a=\"foo\"; a*=utf-8\\'\\'bar')", lambda: http.parse_options_header("text/html; a=\"foo\"; a*=utf-8''bar")),
]
for label, fn in f3_cases:
    print(f"  [RESULT] {label} -> {fn()!r}")

print("\n=== FINDING 4: MultipartDecoder partial boundary (#3285 + whitespace boundary swallowing) ===")


def mp_events(boundary, chunks):
    dec = MultipartDecoder(boundary)
    evs = []
    ci = 0
    fed_end = False
    while True:
        ev = dec.next_event()
        if ev.__class__.__name__ == "NeedData":
            if ci < len(chunks):
                dec.receive_data(chunks[ci])
                ci += 1
            elif not fed_end:
                dec.receive_data(None)
                fed_end = True
            else:
                break
            continue
        evs.append(ev)
        if isinstance(ev, Epilogue):
            break
    return evs


def trace_first_flush(boundary, chunks):
    dec = MultipartDecoder(boundary)
    for idx, ch in enumerate(chunks):
        dec.receive_data(ch)
        ev = dec.next_event()
        print(f"    after chunk[{idx}]={ch!r} -> event={ev!r}, remaining_buf={bytes(dec.buffer)!r}, state={dec.state.name}")


b_empty = b'--WZBOUND\r\nContent-Disposition: form-data; name="a"\r\n\r\n\r\n--WZBOUND--\r\n'
print("  4a. Issue #3285 empty field:")
print(f"    whole events:  {mp_events(b'WZBOUND', [b_empty])!r}")
print(f"    1-byte events: {mp_events(b'WZBOUND', [b_empty[i:i+1] for i in range(len(b_empty))])!r}")

print("  4b. Step-by-step flush on closing-dash split:")
trace_first_flush(
    b"WZBOUND",
    [b'--WZBOUND\r\nContent-Disposition: form-data; name="a"\r\n\r\n', b"\r\n--WZBOUND", b"-", b"-\r\n"],
)

p1 = b'--WZBOUND\r\nContent-Disposition: form-data; name="a"\r\n\r\nhello\r\n--WZBOUND  '
p2 = b'\r\nContent-Disposition: form-data; name="b"\r\n\r\nworld\r\n--WZBOUND--\r\n'
print("  4c. Trailing horizontal whitespace boundary split (2 spaces):")
print(f"    whole events: {mp_events(b'WZBOUND', [p1 + p2])!r}")
print(f"    split events: {mp_events(b'WZBOUND', [p1, p2])!r}")

print("  4d. Same whitespace split via public MultiPartParser.parse() (buffer_size=len(p1)):")
form_whole, _ = MultiPartParser(buffer_size=65536).parse(io.BytesIO(p1 + p2), b"WZBOUND", len(p1 + p2))
form_split, _ = MultiPartParser(buffer_size=len(p1)).parse(io.BytesIO(p1 + p2), b"WZBOUND", len(p1 + p2))
print(f"    whole MultiPartParser form: {dict(form_whole)!r}")
print(f"    split MultiPartParser form: {dict(form_split)!r}")

print("  4e. MultiPartParser.parse() with DEFAULT buffer_size=65536 (padding positions split after 2 spaces):")
pad_len = 65536 - len(b'--WZBOUND\r\nContent-Disposition: form-data; name="a"\r\n\r\n') - len(b'\r\n--WZBOUND  ')
p_real = b'--WZBOUND\r\nContent-Disposition: form-data; name="a"\r\n\r\n' + (b"x" * pad_len) + b'\r\n--WZBOUND  ' + p2
form_def, _ = MultiPartParser().parse(io.BytesIO(p_real), b"WZBOUND", len(p_real))
print(f"    default 64KiB buffer keys: {list(form_def.keys())!r}")
print(f"    'b' present as separate field: {'b' in form_def}")
print(f"    tail of form['a'] (last 90 bytes): {form_def['a'][-90:]!r}")

print("  4f. Decoy occurrence followed by valid trailing-whitespace boundary:")
d1 = b'--WZBOUND\r\nContent-Disposition: form-data; name="a"\r\n\r\nhi--WZBOUNDxyz\r\n--WZBOUND  '
print(f"    decoy whole events: {mp_events(b'WZBOUND', [d1 + p2])!r}")
print(f"    decoy split events: {mp_events(b'WZBOUND', [d1, p2])!r}")

print("\n=== FINDING 5: ContentSecurityPolicy.from_header() tab separator ===")
csp_tab = ContentSecurityPolicy.from_header("script-src\t'self'; img-src\thttps:")
csp_sp = ContentSecurityPolicy.from_header("script-src 'self'; img-src https:")
print(f"  tab   dict:       {dict(csp_tab)!r}")
print(f"  tab   script_src: {csp_tab.script_src!r}")
print(f"  tab   to_header:  {csp_tab.to_header()!r}")
print(f"  space dict:       {dict(csp_sp)!r}")
print(f"  space script_src: {csp_sp.script_src!r}")
print(f"  space to_header:  {csp_sp.to_header()!r}")

print("\n=== ADDITIONAL CHECKS (ProxyFix & safe_join controls) ===")
captured = {}


@wrappers.Request.application
def pf_app(req):
    captured["scheme"] = req.scheme
    captured["http_host"] = req.environ.get("HTTP_HOST")
    captured["host"] = req.host
    captured["url_root"] = req.url_root
    return wrappers.Response("ok")


Client(ProxyFix(pf_app, x_proto=1, x_port=1)).get(
    "/", headers={"X-Forwarded-Proto": "javascript", "X-Forwarded-Port": "443@evil.com"}
)
print(f"  ProxyFix(x_proto=1, x_port=1) proto=javascript, port=443@evil.com -> {captured!r}")
for p in ["CON", "CON.txt", "CON:stream", "CON :stream", "NUL::$DATA", "a/b/LPT1.txt", "C:foo", "..\\x"]:
    print(f"  safe_join('base', {p!r}) -> {safe_join('base', p)!r}")
