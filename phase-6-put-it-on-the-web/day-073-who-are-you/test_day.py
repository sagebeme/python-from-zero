"""Day 73: Who Are You?"""

import base64
import json
from datetime import datetime, timedelta
from importlib import import_module

import pytest
from fastapi.testclient import TestClient

HALIMA = {"phone": "0700000105", "password": "my goat eats blue maize"}
WRONG = "Wrong phone number or password."


def test_a_hash_does_not_show_the_password(load):
    hash_password = load("passwords.py").hash_password
    stored = hash_password("my goat eats blue maize")
    kind, n, r, p, salt, key = stored.split("$")
    assert (kind, n, r, p) == ("scrypt", "16384", "8", "5")
    assert (len(bytes.fromhex(salt)), len(bytes.fromhex(key))) == (16, 64)
    assert "goat" not in stored


def test_the_same_password_twice_gives_two_hashes(load):
    hash_password = load("passwords.py").hash_password
    assert hash_password("same") != hash_password("same") is not None, "use a new random salt each time"


def test_check_password(load):
    passwords = load("passwords.py")
    stored = passwords.hash_password("my goat eats blue maize")
    assert passwords.check_password("my goat eats blue maize", stored) is True
    assert passwords.check_password("my goat eats blue maiz", stored) is False
    assert passwords.check_password("", stored) is False


def test_check_password_uses_the_costs_in_the_stored_text(load):
    cheap = (
        "scrypt$16$8$1$73616c7473616c7473616c7473616c74$"
        "06d4ee93e2dcc4811ee7a7b0924631409d9d5b5332fe65e0457d24ba5e8c3fe7"
        "922b713c2e8326a68dfbcec3aff3b2131de62d46837f1d5e113a5c9b5f51fba4"
    )  # fmt: skip
    assert load("passwords.py").check_password("old", cheap) is True, "read n, r and p from `stored`"


@pytest.fixture
def app(load):
    app = load("app.py")
    connection = app.database.connect("umoja.db")
    app.database.set_password_hash(connection, HALIMA["phone"], passwords_hash())
    connection.close()
    return app


def passwords_hash():
    """Halima's hash, made by your own hash_password."""
    passwords = import_module("passwords")
    return passwords.hash_password(HALIMA["password"])


@pytest.fixture
def client(app):
    return TestClient(app.app, follow_redirects=False)


def test_strangers_are_sent_to_the_login_page(client):
    response = client.get("/")
    assert response.status_code == 303
    assert response.headers["location"] == "/login"


def test_log_in(client):
    response = client.post("/login", data=HALIMA)
    assert (response.status_code, response.headers.get("location")) == (303, "/"), response.text[:200]
    page = client.get("/")
    assert "Halima Yusuf" in page.text
    assert "KES 1,500" in page.text


def test_wrong_phone_and_wrong_password_look_the_same(client):
    wrong_password = client.post("/login", data={**HALIMA, "password": "not this one at all"})
    no_login = client.post("/login", data={"phone": "0700000104", "password": HALIMA["password"]})
    nobody = client.post("/login", data={"phone": "0799999999", "password": HALIMA["password"]})
    assert wrong_password.status_code == no_login.status_code == nobody.status_code == 401
    pages = [r.text.replace(p, "") for r, p in [(wrong_password, "0700000105"), (no_login, "0700000104")]]
    assert WRONG in pages[0]
    assert pages[0] == pages[1], "the page tells which phone numbers have a login"
    assert client.get("/").status_code == 303, "a wrong password logged somebody in"


def test_the_password_is_never_sent_back(client):
    page = client.post("/login", data={**HALIMA, "password": "a wrong one"}).text
    assert WRONG in page
    assert "a wrong one" not in page


def test_the_cookie_holds_only_the_member_id(client):
    client.post("/login", data=HALIMA)
    cookie = client.cookies.get("session")
    assert cookie, "nothing was put in request.session"
    assert json.loads(base64.b64decode(cookie.split(".")[0])) == {"member_id": 5}


def test_a_changed_cookie_is_worth_nothing(client):
    client.post("/login", data=HALIMA)
    signature = client.cookies.get("session").partition(".")[2]
    forged = base64.b64encode(b'{"member_id": 1}').decode()
    client.cookies.clear()
    response = client.get("/", headers={"cookie": f"session={forged}.{signature}"})
    assert response.status_code == 303


def test_log_out(client):
    client.post("/login", data=HALIMA)
    response = client.post("/logout")
    assert (response.status_code, response.headers.get("location")) == (303, "/login")
    assert client.get("/").status_code == 303, "still logged in"


def test_a_member_who_left_is_logged_out(client, app):
    client.post("/login", data=HALIMA)
    assert client.get("/").status_code == 200
    connection = app.database.connect("umoja.db")
    for table, column in (("logins", "member_id"), ("payments", "member_id"), ("members", "id")):
        connection.execute(f"DELETE FROM {table} WHERE {column} = 5")
    connection.commit()
    connection.close()
    assert client.get("/").status_code == 303


def test_kata_must_wait(load):
    must_wait = load("kata.py").must_wait
    now = datetime(2027, 1, 9, 14, 0)

    def ago(*minutes):
        return [now - timedelta(minutes=m) for m in minutes]

    assert must_wait([], now) is False
    assert must_wait(ago(1, 2, 3, 4), now) is False
    assert must_wait(ago(5, 1, 3, 2, 4), now) is True
    assert must_wait(ago(1, 2, 3, 4, 15), now) is False
    assert must_wait(ago(1, 2, 3, 4, 14, 60), now) is True
