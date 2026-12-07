#!/usr/bin/env python3
import json, re, threading, time, sys
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CATALOG = {
    "products": [
        {"id": "nocturne", "name": "Nocturne", "movement": "Calibre M1, 72h reserve", "base": 4200},
        {"id": "halcyon", "name": "Halcyon", "movement": "Calibre M2, GMT complication", "base": 5600},
        {"id": "equinox", "name": "Equinox", "movement": "Calibre M3, perpetual calendar", "base": 7800},
    ],
    "cases": {"Steel": 0, "Titanium": 900, "Rose gold": 1800},
    "straps": {"Leather": 0, "Mesh": 300, "Alligator": 650},
    "engraving": 150,
}
EMAIL = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")
LOCK = threading.Lock()
LOG = ROOT / "waitlist.jsonl"


class Handler(BaseHTTPRequestHandler):
    def _send(self, code, body, ctype="application/json"):
        data = body if isinstance(body, bytes) else json.dumps(body).encode()
        self.send_response(code)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(data)))
        self.send_header("X-Content-Type-Options", "nosniff")
        self.end_headers()
        self.wfile.write(data)

    def do_GET(self):
        if self.path == "/api/products":
            return self._send(200, CATALOG)
        if self.path in ("/", "/index.html"):
            page = (ROOT / "public" / "index.html").read_bytes()
            return self._send(200, page, "text/html; charset=utf-8")
        self._send(404, {"error": "Not found."})

    def do_POST(self):
        if self.path != "/api/waitlist":
            return self._send(404, {"error": "Not found."})
        try:
            n = int(self.headers.get("Content-Length", "0"))
        except ValueError:
            return self._send(400, {"error": "Bad request."})
        if n <= 0 or n > 2048:
            return self._send(400, {"error": "Request body must be under 2 KB."})
        try:
            email = str(json.loads(self.rfile.read(n)).get("email", "")).strip().lower()
        except (ValueError, AttributeError):
            return self._send(400, {"error": "Send JSON like {\"email\": \"you@example.com\"}."})
        if len(email) > 254 or not EMAIL.match(email):
            return self._send(400, {"error": "Enter an email address like name@example.com."})
        with LOCK:
            with LOG.open("a", encoding="utf-8") as f:
                f.write(json.dumps({"email": email, "at": int(time.time())}) + "\n")
        self._send(201, {"ok": True})

    def log_message(self, fmt, *args):
        sys.stderr.write("%s %s\n" % (self.address_string(), fmt % args))


if __name__ == "__main__":
    port = int(sys.argv[1]) if len(sys.argv) > 1 else 8000
    print("Meridian Atelier on http://localhost:%d" % port)
    ThreadingHTTPServer(("", port), Handler).serve_forever()
