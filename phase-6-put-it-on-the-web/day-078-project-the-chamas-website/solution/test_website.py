"""My tests for Umoja's website. Run them with: python course.py run 78 test_website.py"""

import re
import sys
from importlib import import_module

import database
import pretend_mpesa
import pytest
from fastapi.testclient import TestClient
from passwords import hash_password
from payments import save_request

PASSWORD = "my goat eats blue maize"
CALLBACK_SECRET = "a-callback-secret-for-tests-0123456789"


@pytest.fixture
def db(tmp_path, monkeypatch):
    """A new database for one test, in which Halima (5) can log in."""
    path = str(tmp_path / "test.db")
    monkeypatch.setenv("UMOJA_SECRET_KEY", "a-key-for-tests-only-0123456789abcdef")
    monkeypatch.setenv("UMOJA_CALLBACK_SECRET", CALLBACK_SECRET)
    monkeypatch.setenv("UMOJA_DATABASE", path)
    database.create_if_missing(path)
    monkeypatch.setattr(database, "DATABASE", path)
    db = database.connect(path)
    database.set_login(db, "0700000105", hash_password(PASSWORD), "member")
    yield db
    db.close()


@pytest.fixture
def halima(db, monkeypatch):
    """Halima's browser, logged in."""
    app = import_module("app").app
    monkeypatch.setattr(database, "DATABASE", db.execute("PRAGMA database_list").fetchone()["file"])
    client = TestClient(app, follow_redirects=False)
    word = re.findall(r'name="csrf" value="([^"]+)"', client.get("/login").text)[0]
    client.post("/login", data={"phone": "0700000105", "password": PASSWORD, "csrf": word})
    return client


def test_halima_sees_her_savings(halima):
    """Her own page has her name and KES 1,500."""
    page = halima.get("/")
    assert page.status_code == 200
    assert "Halima Yusuf" in page.text
    assert "KES 1,500" in page.text


def test_halima_does_not_see_kevins_page(halima):
    """/members/4 answers 403, and Kevin's name isn't in the answer."""
    page = halima.get("/members/4")
    assert page.status_code == 403
    assert "Kevin" not in page.text


def test_a_repeated_callback_counts_once(halima, db):
    """The same paid callback, sent two times, adds 500 to Halima's savings and not 1,000."""
    save_request(db, "ws_CO_1", 5, 500)
    body = pretend_mpesa.paid_callback("ws_CO_1", 500, "254700000105", "TA94K7QX2M")
    for _ in range(2):
        halima.post(f"/mpesa/callback/{CALLBACK_SECRET}", json=body)
    assert database.savings_of(db, 5) == 2000


if __name__ == "__main__":
    # The last two only make pytest quieter: no folder for its own notes, and no warning about FastAPI's helpers.
    sys.exit(pytest.main([__file__, "-q", "-p", "no:cacheprovider", "-W", "ignore::pytest.PytestAssertRewriteWarning"]))
