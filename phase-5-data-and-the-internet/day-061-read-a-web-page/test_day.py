"""Day 61: Read a Web Page."""

import threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

import pytest
import requests

ROBOTS = "User-agent: *\nDisallow: /customers\n"


class Site:
    """The test's own website. `pages` holds path: (status, text), and `seen` lists (path, User-Agent)."""

    def __init__(self):
        self.pages = {"/robots.txt": (200, ROBOTS), "/prices.html": (200, "<p>Bei ✓</p>"), "/customers": (200, "names")}
        self.seen = []
        outer = self

        class Handler(BaseHTTPRequestHandler):
            def do_GET(self):
                outer.seen.append((self.path, self.headers["User-Agent"]))
                status, text = outer.pages.get(self.path, (404, "not found"))
                body = text.encode()
                self.send_response(status)
                self.send_header("Content-Type", "text/html; charset=utf-8")
                self.send_header("Content-Length", str(len(body)))
                self.end_headers()
                self.wfile.write(body)

            def log_message(self, *args):
                pass

        self.server = ThreadingHTTPServer(("127.0.0.1", 0), Handler)
        self.url = f"http://127.0.0.1:{self.server.server_port}"
        self.thread = threading.Thread(target=self.server.serve_forever, kwargs={"poll_interval": 0.02}, daemon=True)
        self.thread.start()

    def close(self):
        self.server.shutdown()
        self.thread.join()
        self.server.server_close()


@pytest.fixture
def site():
    running = Site()
    yield running
    running.close()


def test_read_prices(load, work):
    shop = load("shop.py")
    items = shop.read_prices((work / "prices.html").read_text(encoding="utf-8"))
    assert items == [
        shop.Item("Tea leaves", "500 g", 280),
        shop.Item("Sugar", "2 kg", 320),
        shop.Item("Milk", "12 x 500 ml", 660),
        shop.Item("Wheat & maize flour", "10 kg", 1150),
        shop.Item("Mandazi", "20 pieces", None),
    ]


def test_read_prices_of_an_empty_table(load):
    shop = load("shop.py")
    page = "<table><tr><td>a</td><td>b</td><td>KES 1</td></tr></table><table id='prices'><tr><th>Item</th></tr></table>"
    assert shop.read_prices(page) == [], "only the table with the id prices counts, and its headings aren't items"


def test_allowed(load):
    allowed = load("shop.py").allowed
    assert allowed(ROBOTS, "http://jamii.example/prices.html") is True
    assert allowed(ROBOTS, "http://jamii.example/customers") is False
    assert allowed(ROBOTS, "http://jamii.example/customers/5") is False
    assert allowed("User-agent: *\nDisallow: /\n", "http://jamii.example/prices.html") is False
    assert allowed("", "http://jamii.example/customers") is True, "an empty robots.txt forbids nothing"


def test_allowed_uses_our_own_name(load):
    shop = load("shop.py")
    robots = f"User-agent: {shop.AGENT.split('/')[0]}\nDisallow: /\n\nUser-agent: *\nDisallow:\n"
    assert shop.allowed(robots, "http://jamii.example/prices.html") is False, "this file has a rule for our AGENT"


def test_get_page(load, site):
    shop = load("shop.py")
    assert shop.get_page(site.url, "/prices.html") == "<p>Bei ✓</p>"
    assert site.seen == [("/robots.txt", shop.AGENT), ("/prices.html", shop.AGENT)]


def test_get_page_stays_away(load, site):
    with pytest.raises(PermissionError):
        load("shop.py").get_page(site.url, "/customers")
    assert [path for path, _ in site.seen] == ["/robots.txt"], "it asked for the page although the rules say no"


def test_get_page_without_robots(load, site):
    del site.pages["/robots.txt"]
    assert load("shop.py").get_page(site.url, "/customers") == "names"


def test_get_page_when_something_is_wrong(load, site):
    shop = load("shop.py")
    with pytest.raises(requests.HTTPError):
        shop.get_page(site.url, "/nothing-here")
    site.pages["/robots.txt"] = (500, "")
    site.seen.clear()
    with pytest.raises(requests.HTTPError):
        shop.get_page(site.url, "/prices.html")
    assert len(site.seen) == 1, "if you can't read the rules, don't go in"


def test_the_program(run, site, work):
    site.pages["/prices.html"] = (200, (work / "prices.html").read_text(encoding="utf-8"))
    lines = run("shop.py", site.url).ok().lines
    assert lines[3] == "Wheat & maize flour  10 kg        KES 1,150"
    assert lines[-1].startswith("Left alone:")


def test_kata_links(load):
    page = """<a href="/">Home</a> <a href="delivery.html">Delivery</a> <a name="top">no link</a>
        <a href="https://jamii.example/shop/delivery.html#cost">Cost</a> <a href="../about">About</a>
        <a href="https://elsewhere.example/">Friends</a> <a href="mailto:shop@jamii.example">Write</a>"""
    assert load("kata.py").links(page, "https://jamii.example/shop/prices.html") == [
        "https://jamii.example/",
        "https://jamii.example/shop/delivery.html",
        "https://jamii.example/about",
    ]
