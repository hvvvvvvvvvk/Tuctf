#!/usr/bin/env python3
"""Local practice web challenge: a calculator that trusts its input.
Run:  python3 server.py [--port 8001]   then open http://127.0.0.1:8001/
Listens on 127.0.0.1 only. No internet needed."""
import argparse, json, os
from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import parse_qs

HERE = os.path.dirname(os.path.abspath(__file__))
PAGE = """<!doctype html><meta charset=utf-8><title>Aspiring Calculator</title>
<h1>Aspiring Calculator</h1>
<form method=post action=/calc><input name=expr size=50 placeholder="2+2">
<button>=</button></form><pre>%s</pre>"""

def calc(expr):
    # "Security": block the obvious file name. This filter is the weak point.
    if "flag" in expr.lower():
        return "nice try, that word is blocked"
    try:
        return str(eval(expr, {"__builtins__": __builtins__}))
    except Exception as e:
        return "error: %s" % e

class H(BaseHTTPRequestHandler):
    def _send(self, body, code=200):
        data = body.encode()
        self.send_response(code)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)
    def do_GET(self):
        self._send(PAGE % "")
    def do_POST(self):
        n = int(self.headers.get("Content-Length", 0))
        form = parse_qs(self.rfile.read(n).decode())
        expr = form.get("expr", [""])[0]
        self._send(PAGE % calc(expr).replace("<", "&lt;"))
    def log_message(self, *a):
        pass

if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--port", type=int, default=8001)
    a = ap.parse_args()
    os.chdir(HERE)
    print("listening on http://127.0.0.1:%d/" % a.port, flush=True)
    HTTPServer(("127.0.0.1", a.port), H).serve_forever()
