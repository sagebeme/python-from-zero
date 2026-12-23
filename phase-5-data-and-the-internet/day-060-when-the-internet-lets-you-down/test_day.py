"""Day 60: When the Internet Lets You Down."""

import json
import threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

import pytest
import requests


class Server:
    """The test's own server. It answers with the statuses in `plan`, one after the other. "slow" never answers."""

    def __init__(self):
        self.plan = []
        self.asked = 0
        self.closing = threading.Event()
        outer = self

        class Handler(BaseHTTPRequestHandler):
            def do_GET(self):
                outer.asked += 1
                status = outer.plan.pop(0) if outer.plan else 200
                if status == "slow":
                    outer.closing.wait(5)
                    return
                body = json.dumps({"savings": 23400}).encode() if status == 200 else b"{}"
                self.send_response(status)
                self.send_header("Content-Length", str(len(body)))
                self.end_headers()
                self.wfile.write(body)

            def log_message(self, *args):
                pass

        self.server = ThreadingHTTPServer(("127.0.0.1", 0), Handler)
        self.url = f"http://127.0.0.1:{self.server.server_port}/"
        self.thread = threading.Thread(target=self.server.serve_forever, kwargs={"poll_interval": 0.02}, daemon=True)
        self.thread.start()

    def close(self):
        self.closing.set()
        self.server.shutdown()
        self.thread.join()
        self.server.server_close()


@pytest.fixture
def server():
    running = Server()
    yield running
    running.close()


@pytest.fixture
def fetch(load):
    return load("fetch.py")


def test_worth_retrying(fetch):
    assert [s for s in (200, 400, 401, 404, 429, 500, 502, 503, 504, 599) if fetch.worth_retrying(s)] == [
        429, 500, 502, 503, 504, 599,
    ]  # fmt: skip


def test_never_repeat_a_payment(fetch):
    assert fetch.worth_retrying(503, "GET") is True
    assert fetch.worth_retrying(503, "POST") is False, "a POST may have been done already: don't send it twice"


def test_waits(fetch):
    assert fetch.waits(4) == [1, 2, 4]
    assert fetch.waits(3, first=0.5) == [0.5, 1]
    assert fetch.waits(1) == [], "with one try, there's nothing to wait for"


def test_fetch_when_all_is_well(fetch, server):
    slept = []
    assert fetch.fetch(server.url, sleep=slept.append).json() == {"savings": 23400}
    assert (server.asked, slept) == (1, [])


def test_fetch_tries_again(fetch, server):
    server.plan = [503, 429]
    slept = []
    assert fetch.fetch(server.url, sleep=slept.append).json() == {"savings": 23400}
    assert (server.asked, slept) == (3, [1, 2])


def test_fetch_gives_up(fetch, server):
    server.plan = [500] * 10
    slept = []
    with pytest.raises(requests.HTTPError):
        fetch.fetch(server.url, tries=3, sleep=slept.append)
    assert server.asked == 3, "three tries, and no more"
    assert slept == [1, 2], "after the last try, there's no reason to wait"


def test_fetch_does_not_repeat_our_own_mistake(fetch, server):
    server.plan = [404] * 10
    slept = []
    with pytest.raises(requests.HTTPError):
        fetch.fetch(server.url, sleep=slept.append)
    assert (server.asked, slept) == (1, []), "a 404 stays a 404, however often you ask"


def test_fetch_after_a_timeout(fetch, server):
    server.plan = ["slow"]
    slept = []
    assert fetch.fetch(server.url, timeout=0.3, sleep=slept.append).json() == {"savings": 23400}
    assert slept == [1]


def test_fetch_when_nobody_answers(fetch, server):
    server.close()
    slept = []
    with pytest.raises(requests.ConnectionError):
        fetch.fetch(server.url, tries=2, sleep=slept.append)
    assert slept == [1]


def test_fetch_or_saved(fetch, server, work):
    file = work / "savings.json"
    assert fetch.fetch_or_saved(server.url, file, sleep=lambda s: None) == ({"savings": 23400}, True)
    file.write_text('{"savings": 1}', encoding="utf-8")
    assert fetch.fetch_or_saved(server.url, file, sleep=lambda s: None) == ({"savings": 23400}, True)
    server.plan = [500] * 10
    assert fetch.fetch_or_saved(server.url, file, sleep=lambda s: None) == ({"savings": 23400}, False)


def test_fetch_or_saved_with_nothing_saved(fetch, server, work):
    server.plan = [500] * 10
    with pytest.raises(requests.HTTPError):
        fetch.fetch_or_saved(server.url, work / "savings.json", sleep=lambda s: None)


def test_kata_retry_after(load):
    retry_after = load("kata.py").retry_after
    assert retry_after({"Retry-After": "2"}, usual=1) == 2
    assert retry_after({"Retry-After": "0"}, usual=1) == 0
    assert retry_after({}, usual=4) == 4
    assert retry_after({"Retry-After": "86400"}, usual=1) == 60, "nobody wants to wait a whole day"
    assert retry_after({"Retry-After": "Sat, 09 Jan 2027 11:00:00 GMT"}, usual=4) == 4
    assert retry_after({"Retry-After": "-5"}, usual=4) == 4
