"""Ready to use: a made-up shop's website, on your own computer only.

Start it in a second terminal, and stop it with Ctrl+C:

    python course.py run 61 server.py
"""

from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

PORT = 8061


class Shop(BaseHTTPRequestHandler):
    def do_GET(self) -> None:
        status, content_type = 200, "text/html"
        if self.path == "/robots.txt":
            text, content_type = Path("robots.txt").read_text(encoding="utf-8"), "text/plain"
        elif self.path in ("/", "/prices.html"):
            text = Path("prices.html").read_text(encoding="utf-8")
        elif self.path == "/customers":
            text = "<h1>Our customers</h1><p>Names and phone numbers. Not for programs.</p>"
        else:
            status, text = 404, "<h1>Not found</h1>"
        body = text.encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", f"{content_type}; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)


def make_server(port: int = PORT) -> ThreadingHTTPServer:
    """Return a server for this computer only. Port 0 means: any port that's free."""
    return ThreadingHTTPServer(("127.0.0.1", port), Shop)


if __name__ == "__main__":
    with make_server() as server:
        print(f"Open http://127.0.0.1:{PORT}/prices.html in your browser. Ctrl+C stops the server.")
        try:
            server.serve_forever()
        except KeyboardInterrupt:
            print("Stopped.")
