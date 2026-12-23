"""Ready to use: a server with bad days, on your own computer only. Start it in a second terminal, stop it with Ctrl+C.

    python course.py run 60 server.py

/steady    always answers
/flaky     answers 503 twice, then works, then 503 twice again...
/busy      answers 429 (too many requests) with Retry-After: 2, and works the next time
/slow      takes 4 seconds
/down      always answers 500
"""

import json
import time
from collections import Counter
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

PORT = 8060


class BadDay(BaseHTTPRequestHandler):
    asked: Counter[str]

    def do_GET(self) -> None:
        self.asked[self.path] += 1
        times = self.asked[self.path]
        status = 200
        if self.path == "/slow":
            time.sleep(4)
        elif self.path == "/down" or (self.path == "/flaky" and times % 3 != 0):
            status = 500 if self.path == "/down" else 503
        elif self.path == "/busy" and times % 2 != 0:
            status = 429
        elif self.path not in ("/steady", "/flaky", "/busy"):
            status = 404
        body = json.dumps({"savings": 23400} if status == 200 else {"error": status}).encode("utf-8")
        try:
            self.send_response(status)
            if status == 429:
                self.send_header("Retry-After", "2")
            self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)
        except ConnectionError:
            pass  # the client got tired of waiting and left


def make_server(port: int = PORT) -> ThreadingHTTPServer:
    """Return a server for this computer only. Port 0 means: any port that's free."""
    return ThreadingHTTPServer(("127.0.0.1", port), type("CountingBadDay", (BadDay,), {"asked": Counter()}))


if __name__ == "__main__":
    with make_server() as server:
        print(f"Waiting for requests at http://127.0.0.1:{PORT}. Ctrl+C stops the server.")
        try:
            server.serve_forever()
        except KeyboardInterrupt:
            print("Stopped.")
