from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import urlsplit
import os

root = Path(__file__).resolve().parents[1]
if os.getenv("CODESPACES") == "true" and os.getenv("GITHUB_USER", "").lower() != "stellayuan718":
    raise SystemExit("Owner account required")

class Atlas(SimpleHTTPRequestHandler):
    def send_head(self):
        name = {"/": "index.html", "/index.html": "index.html",
                "/antenna_atlas.json": "antenna_atlas.json"}.get(urlsplit(self.path).path)
        if not name:
            self.send_error(404)
            return
        self.path = "/" + name
        return super().send_head()

    def end_headers(self):
        self.send_header("Cache-Control", "private, no-store")
        self.send_header("Referrer-Policy", "no-referrer")
        super().end_headers()

os.chdir(root)
ThreadingHTTPServer(("127.0.0.1", 8765), Atlas).serve_forever()
