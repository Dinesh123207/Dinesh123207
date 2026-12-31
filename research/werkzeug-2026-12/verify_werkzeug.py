import io
import sys

sys.path.insert(0, r"C:\Users\whfl\.gemini\antigravity\brain\532c14e1-3995-4613-a8ae-2a94ee244613\scratch\markupsafe\src")
sys.path.insert(0, r"c:\Users\whfl\Desktop\google\werkzeug\src")

from werkzeug import http, wrappers
from werkzeug.datastructures import ContentSecurityPolicy, Headers
from werkzeug.formparser import _FormDataParser
from werkzeug.middleware.proxy_fix import ProxyFix
from werkzeug.routing import Map, Rule
from werkzeug.sansio.multipart import Data, Epilogue, MultipartDecoder
from werkzeug.security import safe_join


def run_case(label, fn):
    try:
        res = fn()
        print(f"[RESULT] {label}: {res!r}")
    except Exception as e:
        print(f"[RAISED] {label}: {type(e).__name__}: {e}")


print("=== Finding 1: dump_cookie control byte escaping (0x00..0x1F) ===")
unescaped = []
for b in range(0x20):
    ch = chr(b)
    rv = http.dump_cookie("a", ch, path=None)
    if ch in rv:
        unescaped.append(f"0x{b:02x}")
print(f"[RESULT] Unescaped control bytes in 0x00..0x1F: {unescaped}")
rv_esc = http.dump_cookie("a", "\x1b[31m", path=None)
print(f"[RESULT] dump_cookie('a', '\\x1b[31m'): {rv_esc!r}")
h = Headers()
run_case("Headers.add('Set-Cookie', rv_esc)", lambda: (h.add("Set-Cookie", rv_esc), h.get("Set-Cookie"))[1])

print("\n=== Finding 2: Unhandled UnicodeDecodeError on invalid raw UTF-8 ===")
run_case(
    "request.args (FIXED in #3357)",
    lambda: dict(
        wrappers.Request.from_values(
            environ_overrides={"QUERY_STRING": "a=\xff&b=ok"}
        ).args
    ),
)
run_case("http.parse_cookie('s=\\xff')", lambda: http.parse_cookie("s=\xff"))
run_case(
    "Request.cookies with Cookie: s=\\xff",
    lambda: dict(
        wrappers.Request.from_values(headers={"Cookie": "s=\xff"}).cookies
    ),
)
run_case(
    "Request.full_path with QUERY_STRING='a=\\xff'",
    lambda: wrappers.Request.from_values(
        environ_overrides={"QUERY_STRING": "a=\xff"}
    ).full_path,
)
run_case(
    "Map.bind_to_request with QUERY_STRING='a=\\xff'",
    lambda: Map([Rule("/")]).bind_to_request(
        wrappers.Request.from_values(environ_overrides={"QUERY_STRING": "a=\xff"})
    ),
)
run_case(
    "Request.form (urlencoded, silent=True) b'a=\\xff&b=ok'",
    lambda: dict(
        wrappers.Request.from_values(
            method="POST",
            content_type="application/x-www-form-urlencoded",
            data=b"a=\xff&b=ok",
        ).form
    ),
)
run_case(
    "_FormDataParser(silent=False)._parse_urlencoded b'a=\\xff'",
    lambda: _FormDataParser(silent=False)._parse_urlencoded(
        io.BytesIO(b"a=\xff"), "application/x-www-form-urlencoded", 4, {}
    ),
)


def decode_multipart_bad_header():
    body = b'--B\r\nContent-Disposition: form-data; name="a"\r\nX-Test: \xff\r\n\r\nhi\r\n--B--\r\n'
    dec = MultipartDecoder(b"B")
    dec.receive_data(body)
    dec.receive_data(None)
    events = []
    while True:
        ev = dec.next_event()
        events.append(ev)
        if isinstance(ev, Epilogue):
            break
    return events


run_case("MultipartDecoder non-UTF-8 part header", decode_multipart_bad_header)
run_case(
    "Request.form (multipart, non-UTF-8 header, silent=True)",
    lambda: dict(
        wrappers.Request.from_values(
            method="POST",
            content_type="multipart/form-data; boundary=B",
            data=b'--B\r\nContent-Disposition: form-data; name="a"\r\nX-Test: \xff\r\n\r\nhi\r\n--B--\r\n',
        ).form
    ),
)

print("\n=== Finding 3: PR #3383 edge cases in parse_dict_header / parse_options_header ===")
run_case("parse_dict_header(\"a*=utf-8''%22foo%22\")", lambda: http.parse_dict_header("a*=utf-8''%22foo%22"))
run_case("parse_dict_header(\"a*=utf-8''%22a%5Cb%22\")", lambda: http.parse_dict_header("a*=utf-8''%22a%5Cb%22"))
run_case("parse_options_header(\"text/html; a*=utf-8''%22foo%22\")", lambda: http.parse_options_header("text/html; a*=utf-8''%22foo%22"))
run_case("parse_options_header(\"text/html; *=utf-8''abc\")", lambda: http.parse_options_header("text/html; *=utf-8''abc"))
run_case("parse_dict_header(\"*=utf-8''abc\")", lambda: http.parse_dict_header("*=utf-8''abc"))
run_case("parse_options_header(\"text/html; a*=utf-8''abc\\n\")", lambda: http.parse_options_header("text/html; a*=utf-8''abc\n"))
run_case("parse_dict_header(\"a*=utf-8''abc\\n\")", lambda: http.parse_dict_header("a*=utf-8''abc\n"))

print("\n=== Finding 4: MultipartDecoder partial boundary (issue #3285 + trailing whitespace) ===")


def mp_parse(boundary, chunks):
    dec = MultipartDecoder(boundary)
    out = bytearray()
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
        if isinstance(ev, Data):
            out.extend(ev.data)
        if isinstance(ev, Epilogue):
            break
    return bytes(out)


b_empty = b'--WZBOUND\r\nContent-Disposition: form-data; name="a"\r\n\r\n\r\n--WZBOUND--\r\n'
print(f"[RESULT] empty field whole:      {mp_parse(b'WZBOUND', [b_empty])!r}")
print(f"[RESULT] empty field 1-byte:     {mp_parse(b'WZBOUND', [b_empty[i:i+1] for i in range(len(b_empty))])!r}")

part1 = b'--WZBOUND\r\nContent-Disposition: form-data; name="a"\r\n\r\nhello\r\n--WZBOUND  '
part2 = b'\r\nContent-Disposition: form-data; name="b"\r\n\r\nworld\r\n--WZBOUND--\r\n'
print(f"[RESULT] ws-boundary whole:      {mp_parse(b'WZBOUND', [part1 + part2])!r}")
print(f"[RESULT] ws-boundary split-ws:   {mp_parse(b'WZBOUND', [part1, part2])!r}")

print("\n=== Finding 5: ContentSecurityPolicy.from_header tab separator ===")
run_case(
    "CSP tab sep dict",
    lambda: dict(ContentSecurityPolicy.from_header("script-src\t'self'; img-src\thttps:")),
)
run_case(
    "CSP tab sep script_src attr",
    lambda: ContentSecurityPolicy.from_header("script-src\t'self'").script_src,
)

print("\n=== Extra Checks: dump_cookie domain, ProxyFix, safe_join ===")
run_case(
    "dump_cookie domain='example.com;evil'",
    lambda: http.dump_cookie("a", "b", domain="example.com;evil", path=None),
)
run_case(
    "ProxyFix x_proto='javascript' url_root",
    lambda: wrappers.Request.from_values(
        environ_overrides={
            "HTTP_HOST": "example.com",
            "HTTP_X_FORWARDED_PROTO": "javascript",
        }
    ).url_root,
)


def proxyfix_test(headers):
    captured = {}

    @wrappers.Request.application
    def app(req):
        captured["scheme"] = req.scheme
        captured["http_host"] = req.environ.get("HTTP_HOST")
        captured["host"] = req.host
        captured["url_root"] = req.url_root
        return wrappers.Response("ok")

    wrapped = ProxyFix(app, x_proto=1, x_port=1)
    from werkzeug.test import Client

    Client(wrapped).get("/", headers=headers)
    return captured


run_case(
    "ProxyFix proto=javascript, port=443@evil.com",
    lambda: proxyfix_test(
        {"X-Forwarded-Proto": "javascript", "X-Forwarded-Port": "443@evil.com"}
    ),
)
for p in ["CON", "CON.txt", "CON:stream", "CON :stream", "NUL::$DATA", "a/b/LPT1.txt", "C:foo", "..\\x"]:
    run_case(f"safe_join('base', {p!r})", lambda p=p: safe_join("base", p))
