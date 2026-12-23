"""Day 72: Test the Website. These tests test your tests.

First yours must pass on the good website. Then we break the website on purpose, and at least one of yours must fail.
"""

import sqlite3

import pytest
from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from fastapi.testclient import TestClient

good_website = []  # how your tests did on the good website: asked once, then remembered


@pytest.fixture
def passes(run):
    def passes():
        return run("test_website.py", timeout=60).code == 0

    return passes


@pytest.fixture
def break_it(work):
    def break_it(file, good, bad):
        path = work / file
        text = path.read_text(encoding="utf-8")
        assert good in text, f"{file} has been changed. Today only test_website.py and kata.py are yours"
        path.write_text(text.replace(good, bad), encoding="utf-8")

    return break_it


@pytest.mark.parametrize(
    ("what", "file", "good", "bad"),
    [
        ("the first page shows no names", "templates/members.html", "{{ member.name }}", "Member"),
        ("the savings are wrong", "database.py", "COALESCE(SUM(payments.amount), 0)", "COUNT(payments.amount)"),
        ("an unknown member gives a 200", "app.py", "status_code=404", "status_code=200"),
        ("a new member isn't saved", "app.py", "database.add_member(db, name.strip(), phone.strip())", "pass"),
        ("the form has no redirect", "app.py", 'RedirectResponse("/", status_code=303)', 'HTMLResponse("ok")'),
        ("a number we have gets no message", "app.py", '"We already have a member with this number."', '"Oh."'),
        ("the same phone number gets in twice", "schema.sql", "phone TEXT NOT NULL UNIQUE", "phone TEXT NOT NULL"),
    ],
)
def test_your_tests_notice(run, passes, break_it, what, file, good, bad):
    if not good_website:
        good_website.append(run("test_website.py", timeout=60))
    result = good_website[0]
    assert result.code == 0, f"Your tests should pass on the good website:\n{result.out[-1500:]}{result.err[-500:]}"
    break_it(file, good, bad)
    assert not passes(), f"We broke the website ({what}), and all your tests still passed"


def test_your_tests_leave_the_real_database_alone(run, work, passes, break_it):
    assert passes(), "your tests should pass on the good website"
    db = sqlite3.connect(work / "umoja.db")
    count = db.execute("SELECT COUNT(*) FROM members").fetchone()[0]
    db.close()
    assert count == 12, "your tests added members to umoja.db. Is get_db replaced?"
    break_it("app.py", "database.add_member(db, name.strip(), phone.strip())", "pass")
    assert not passes(), "write test_join first"


def site(**pages):
    app = FastAPI()
    for name, html in pages.items():
        app.get("/" if name == "home" else f"/{name}", response_class=HTMLResponse)(lambda html=html: html)
    return TestClient(app)


def test_kata_broken_links(load):
    broken_links = load("kata.py").broken_links
    client = site(
        home='<a href="/about">About</a> <a href="/gone">Gone</a> <a href="https://example.com/x">Else</a> <a>No</a>',
        about='<a href="/">Home</a> <a href="/about">Here</a> <a href="/deep">Deep</a>',
        deep='<a href="/also-gone">x</a>',
        lonely="nobody links to me",
    )
    assert broken_links(client) == ["/also-gone", "/gone"]
    assert broken_links(client, "/deep") == ["/also-gone"]
    assert broken_links(client, "/lonely") == []
