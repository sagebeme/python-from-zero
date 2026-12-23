"""A very small web server, on your own computer only. Start it in a second terminal, and stop it with Ctrl+C.

    python course.py run 58 server.py
"""

from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import parse_qs, urlsplit

PORT = 8058
HOME = "<h1>Umoja Savings Group</h1><p>When is the <a href='/next-meeting'>next meeting</a>?</p>"


def answer(address: str) -> tuple[int, str, str]:
    """Return the answer to a GET request for `address`, as (status, content type, body).

    /                    200, text/html, the text HOME
    /next-meeting        200, text/plain, 2027-01-09 14:00
    /hello?name=Halima   200, text/plain, Karibu, Halima!   (without a name: 400, text/plain, Who are you?)
    anything else        404, text/plain, Not found
    """
    parts = urlsplit(address)
    if parts.path == "/":
        return 200, "text/html", HOME
    if parts.path == "/next-meeting":
        return 200, "text/plain", "2027-01-09 14:00"
    if parts.path == "/hello":
        names = parse_qs(parts.query).get("name")
        if not names:
            return 400, "text/plain", "Who are you?"
        return 200, "text/plain", f"Karibu, {names[0]}!"
    return 404, "text/plain", "Not found"


class Umoja(BaseHTTPRequestHandler):
    """Ready to use. Python calls do_GET for each GET request, with the address in self.path."""

    def do_GET(self) -> None:
        status, content_type, text = answer(self.path)
        body = text.encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", f"{content_type}; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)


def make_server(port: int = PORT) -> ThreadingHTTPServer:
    """Return a server for this computer only. Port 0 means: any port that's free. Call serve_forever() to start it."""
    return ThreadingHTTPServer(("127.0.0.1", port), Umoja)


if __name__ == "__main__":
    with make_server() as server:
        print(f"Open http://127.0.0.1:{PORT} in your browser. Ctrl+C stops the server.")
        try:
            server.serve_forever()
        except KeyboardInterrupt:
            print("Stopped.")
