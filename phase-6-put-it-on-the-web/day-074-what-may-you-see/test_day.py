"""Day 74: What May You See?"""

import hashlib

import pytest
from bs4 import BeautifulSoup
from fastapi.testclient import TestClient

PASSWORD = "my goat eats blue maize"
ATIENO, HALIMA = "0700000101", "0700000105"


def cheap_hash():
    """The password's hash with very little work, so that the tests are fast. The costs are in the text."""
    key = hashlib.scrypt(PASSWORD.encode(), salt=b"salt" * 4, n=16, r=8, p=1)
    return f"scrypt$16$8$1${(b'salt' * 4).hex()}${key.hex()}"


@pytest.fixture
def app(load):
    app = load("app.py")
    stored = cheap_hash()
    with_logins = app.database.connect("umoja.db")
    app.database.set_login(with_logins, ATIENO, stored, "treasurer")
    app.database.set_login(with_logins, HALIMA, stored, "member")
    with_logins.close()
    return app


def word_in(page):
    """The csrf word in the page's last form."""
    boxes = BeautifulSoup(page.text, "html.parser").select('form input[type="hidden"][name="csrf"]')
    assert boxes, f"there's no form with a hidden csrf box in the page (status {page.status_code})"
    word = boxes[-1].get("value")
    assert word and word != "None", "the csrf word is empty. Does csrf_token return it?"
    return word


@pytest.fixture
def visit(app):
    def visit(phone=None):
        client = TestClient(app.app, follow_redirects=False)
        if phone:
            form = {"phone": phone, "password": PASSWORD, "csrf": word_in(client.get("/login"))}
            response = client.post("/login", data=form)
            assert response.status_code == 303, response.text[:200]
        return client

    return visit


def payments(app, member_id):
    db = app.database.connect("umoja.db")
    found = [(p["amount"], p["kind"]) for p in app.database.payments_of(db, member_id)]
    db.close()
    return found


def test_the_word_stays_the_same_during_a_visit(visit):
    client = visit()
    first = word_in(client.get("/login"))
    assert len(first) >= 32, "use secrets.token_urlsafe()"
    assert word_in(client.get("/login")) == first
    assert word_in(visit().get("/login")) != first, "every visitor needs their own word"


def test_a_form_without_the_word_is_refused(visit):
    client = visit()
    form = {"phone": HALIMA, "password": PASSWORD}
    assert client.post("/login", data=form).status_code == 403
    word = word_in(client.get("/login"))
    assert client.post("/login", data={**form, "csrf": "guess"}).status_code == 403
    assert client.post("/login", data={**form, "csrf": "é"}).status_code == 403
    assert client.post("/login", data={**form, "csrf": word}).status_code == 303


def test_a_member_sees_their_own_page(visit):
    client = visit(HALIMA)
    assert client.get("/").headers["location"] == "/members/5"
    page = client.get("/members/5")
    assert page.status_code == 200
    assert "Halima Yusuf" in page.text


def test_a_member_sees_nobody_elses(visit):
    client = visit(HALIMA)
    response = client.get("/members/4")
    assert response.status_code == 403
    assert "Kevin" not in response.text


def test_a_member_can_not_find_out_who_exists(visit):
    client = visit(HALIMA)
    there, not_there = client.get("/members/4"), client.get("/members/99")
    assert there.status_code == not_there.status_code == 403, "check the permission before you look in the database"
    assert there.text == not_there.text


def test_the_treasurer_sees_everybody(visit):
    client = visit(ATIENO)
    assert client.get("/").headers["location"] == "/treasurer"
    assert "Kevin Mutua" in client.get("/treasurer").text
    assert "Kevin Mutua" in client.get("/members/4").text
    assert client.get("/members/99").status_code == 404


def test_the_treasurers_page_is_closed_to_others(visit):
    assert visit(HALIMA).get("/treasurer").status_code == 403
    stranger = visit().get("/treasurer")
    assert (stranger.status_code, stranger.headers.get("location")) == (303, "/login")


def test_the_treasurer_records_a_fine(visit, app):
    client = visit(ATIENO)
    form = {"member_id": 5, "amount": 50, "csrf": word_in(client.get("/treasurer"))}
    response = client.post("/treasurer/fines", data=form)
    assert (response.status_code, response.headers.get("location")) == (303, "/treasurer"), response.text
    assert (50, "fine") in payments(app, 5)
    assert client.post("/treasurer/fines", data={**form, "amount": 0}).status_code == 422
    assert client.post("/treasurer/fines", data={**form, "member_id": 99}).status_code == 404


def test_a_forged_form_records_nothing(visit, app):
    client = visit(ATIENO)
    client.get("/treasurer")
    response = client.post("/treasurer/fines", data={"member_id": 5, "amount": 5000})
    assert response.status_code == 403
    assert (5000, "fine") not in payments(app, 5)


def test_hiding_the_link_is_not_enough(visit, app):
    client = visit(HALIMA)
    word = word_in(client.get("/members/5"))
    response = client.post("/treasurer/fines", data={"member_id": 4, "amount": 50, "csrf": word})
    assert response.status_code == 403, "a member recorded a fine"
    assert payments(app, 4).count((50, "fine")) == 1


def test_kata_allowed(load):
    allowed = load("kata.py").allowed
    assert allowed("treasurer", "record a payment") is True
    assert allowed("secretary", "record a payment") is False
    assert allowed("member", "see own savings") is True
    assert allowed("member", "delete everything") is False, "an action the rules don't know: no"
    assert allowed("visitor", "see own savings") is False
    assert allowed(None, "see own savings") is False
    assert allowed(None, "read", {"read": {None}}) is False
