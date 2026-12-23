"""Day 69: Real Pages."""

import pytest
from bs4 import BeautifulSoup
from fastapi.testclient import TestClient


@pytest.fixture
def app(load):
    return load("app.py")


@pytest.fixture
def page(app):
    client = TestClient(app.app)

    def page(address):
        response = client.get(address)
        assert response.status_code == 200, f"GET {address} answered {response.status_code}: {response.text[:200]}"
        assert response.headers["content-type"].startswith("text/html"), "this is not a web page"
        return BeautifulSoup(response.text, "html.parser")

    return page


def test_kes(app):
    assert app.kes(12500) == "KES 12,500"
    assert app.kes(0) == "KES 0"


def test_the_list_has_a_row_for_every_member(page):
    rows = page("/").select("tbody tr") or page("/").select("tr")
    text = [" ".join(row.get_text(" ").split()) for row in rows]
    assert "Kevin Mutua KES 6,500" in text
    assert "Halima Yusuf KES 12,500" in text


def test_the_names_are_links(page):
    links = {a.get_text(strip=True): a["href"] for a in page("/").select("main a")}
    assert links.get("Halima Yusuf") == "/members/5"
    assert links.get("Atieno Odhiambo") == "/members/1"


def test_the_total(page):
    assert "KES 47,000" in page("/").main.get_text(), "the page doesn't show the total of all savings"


def test_no_members_yet(app, page, monkeypatch):
    monkeypatch.setattr(app.book, "MEMBERS", [])
    empty = page("/")
    assert "No members yet." in empty.get_text()
    assert not empty.select("table"), "an empty table is no use to anybody"


def test_a_members_page(page):
    member = page("/members/5")
    assert member.h1.get_text(strip=True) == "Halima Yusuf"
    assert member.title.get_text(strip=True) == "Halima Yusuf"
    assert "KES 12,500" in member.main.get_text()
    assert member.select_one('link[href="/static/style.css"]'), "does member.html start from base.html?"


def test_no_such_member(app):
    response = TestClient(app.app).get("/members/99")
    assert response.status_code == 404
    assert response.json()["detail"] == "There is no member with that number."


def test_a_name_can_not_become_html(app, page, monkeypatch):
    monkeypatch.setattr(app.book, "MEMBERS", [{"number": 1, "name": "<b>Kevin</b>", "savings": 500}])
    for address in ("/", "/members/1"):
        assert "<b>Kevin</b>" in page(address).main.get_text(), "the name should be shown exactly as it was typed"
        assert not page(address).select("main b"), "the name turned into HTML. Leave the escaping on"


def test_kata_escape(load):
    escape = load("kata.py").escape
    assert escape("Halima") == "Halima"
    assert escape("<b>Kevin</b>") == "&lt;b&gt;Kevin&lt;/b&gt;"
    assert escape("Ouma & Sons") == "Ouma &amp; Sons"
    assert escape("&lt;") == "&amp;lt;"
    assert escape("\"Mama\" O'Kello") == "&quot;Mama&quot; O&#39;Kello"
