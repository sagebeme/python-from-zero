"""Day 58: How the Web Talks."""

import threading
import urllib.error
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

import pytest


class Practice(BaseHTTPRequestHandler):
    """The test's own server, so client.py is tested without your server.py."""

    def do_GET(self):
        status = int(self.path.strip("/"))
        body = f"Habari, {status} ✓".encode()
        self.send_response(status)
        self.send_header("Content-Type", "text/plain; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, *args):
        pass


@pytest.fixture
def start():
    """start(server) runs a server beside the test and returns its address."""
    running = []

    def start(server):
        thread = threading.Thread(target=server.serve_forever, kwargs={"poll_interval": 0.02}, daemon=True)
        thread.start()
        running.append((server, thread))
        return f"http://127.0.0.1:{server.server_port}"

    yield start
    for server, thread in running:
        server.shutdown()
        thread.join()
        server.server_close()


@pytest.mark.parametrize(
    ("address", "expected"),
    [
        ("/next-meeting", (200, "text/plain", "2027-01-09 14:00")),
        ("/next-meeting?from=njeri", (200, "text/plain", "2027-01-09 14:00")),
        ("/hello?name=Halima", (200, "text/plain", "Karibu, Halima!")),
        ("/hello?name=Mama%20Atieno", (200, "text/plain", "Karibu, Mama Atieno!")),
        ("/hello", (400, "text/plain", "Who are you?")),
        ("/hello?name=", (400, "text/plain", "Who are you?")),
        ("/loans", (404, "text/plain", "Not found")),
    ],
)
def test_answer(load, address, expected):
    assert load("server.py").answer(address) == expected


def test_answer_home_is_html(load):
    server = load("server.py")
    assert server.answer("/") == (200, "text/html", server.HOME)


def test_take_apart(load):
    take_apart = load("client.py").take_apart
    assert take_apart("http://127.0.0.1:8058/hello?name=Mama%20Atieno&lang=sw#top") == {
        "scheme": "http",
        "host": "127.0.0.1",
        "port": 8058,
        "path": "/hello",
        "query": {"name": "Mama Atieno", "lang": "sw"},
    }


def test_take_apart_fills_in_what_is_missing(load):
    take_apart = load("client.py").take_apart
    parts = take_apart("https://umoja.example")
    assert (parts["port"], parts["path"], parts["query"]) == (443, "/", {})
    assert take_apart("http://umoja.example/rules")["port"] == 80


def test_explain(load):
    explain = load("client.py").explain
    assert [explain(status) for status in (200, 201, 301, 400, 404, 500, 503)] == [
        "fine", "fine", "look elsewhere", "our mistake", "our mistake", "the server's mistake", "the server's mistake",
    ]  # fmt: skip
    assert explain(700) == "unknown"


@pytest.mark.parametrize("status", [200, 404, 500])
def test_get(load, start, status):
    url = start(ThreadingHTTPServer(("127.0.0.1", 0), Practice))
    got = load("client.py").get(f"{url}/{status}")
    assert got == (status, "text/plain; charset=utf-8", f"Habari, {status} ✓")


def test_get_when_nobody_answers(load):
    server = ThreadingHTTPServer(("127.0.0.1", 0), Practice)
    port = server.server_port
    server.server_close()
    with pytest.raises(urllib.error.URLError):
        load("client.py").get(f"http://127.0.0.1:{port}/200")


def test_your_client_talks_to_your_server(load, run, start):
    url = start(load("server.py").make_server(0))
    lines = run("client.py", url).ok().lines
    assert "Karibu, Halima!" in lines
    assert "400 (our mistake), text/plain; charset=utf-8" in lines
    assert lines[-3:] == ["GET /loans", "404 (our mistake), text/plain; charset=utf-8", "Not found"]


def test_kata_read_request(load):
    read_request = load("kata.py").read_request
    head = "POST /payments HTTP/1.1\r\nHost: umoja.example:8000\r\nCONTENT-Type:  text/plain"
    raw = head + "\r\n\r\nKevin: 500\r\n\r\nThanks"
    assert read_request(raw) == {
        "method": "POST",
        "path": "/payments",
        "headers": {"host": "umoja.example:8000", "content-type": "text/plain"},
        "body": "Kevin: 500\r\n\r\nThanks",
    }
    assert read_request("GET / HTTP/1.1\r\n\r\n") == {"method": "GET", "path": "/", "headers": {}, "body": ""}
