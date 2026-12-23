"""Day 75: Keep It Secret."""

import hashlib
import logging

import pytest
from bs4 import BeautifulSoup
from fastapi.testclient import TestClient

KEY = "a-key-for-tests-only-0123456789abcdef"
PASSWORD = "my goat eats blue maize"
HALIMA = "0700000105"


def cheap_hash():
    """The password's hash with very little work, so that the tests are fast. The costs are in the text."""
    key = hashlib.scrypt(PASSWORD.encode(), salt=b"salt" * 4, n=16, r=8, p=1)
    return f"scrypt$16$8$1${(b'salt' * 4).hex()}${key.hex()}"


@pytest.fixture
def settings(load, monkeypatch):
    for name in ("UMOJA_SECRET_KEY", "UMOJA_DATABASE", "UMOJA_HTTPS"):
        monkeypatch.delenv(name, raising=False)
    return load("settings.py")


def test_read_all_settings(settings):
    env = {"UMOJA_SECRET_KEY": KEY, "UMOJA_DATABASE": "/data/umoja.db", "UMOJA_HTTPS": "yes", "PATH": "x"}
    found = settings.read_settings(env)
    assert found == settings.Settings(secret_key=KEY, database="/data/umoja.db", https=True)


def test_only_the_key_is_needed(settings):
    assert settings.read_settings({"UMOJA_SECRET_KEY": KEY}) == settings.Settings(KEY, "umoja.db", False)


@pytest.mark.parametrize("key", [None, "", "short"])
def test_a_missing_or_short_key_stops_the_app(settings, key):
    with pytest.raises(settings.SettingsError, match="UMOJA_SECRET_KEY"):
        settings.read_settings({} if key is None else {"UMOJA_SECRET_KEY": key})


def test_all_problems_in_one_message(settings):
    with pytest.raises(settings.SettingsError) as error:
        settings.read_settings({"UMOJA_SECRET_KEY": "hunter2", "UMOJA_HTTPS": "maybe"})
    message = str(error.value)
    assert "UMOJA_SECRET_KEY" in message and "UMOJA_HTTPS" in message
    assert "hunter2" not in message, "the message shows the secret"


def test_printing_the_settings_hides_the_key(settings):
    assert KEY not in repr(settings.Settings(KEY, "umoja.db", False))


def test_mask_phone(load):
    mask_phone = load("private.py").mask_phone
    assert mask_phone(HALIMA) == "*******105"
    for typed in ("", "105", PASSWORD, "+254700000105", "07000001O5"):
        assert mask_phone(typed) == "(not a number)"


def test_without_a_key_the_app_does_not_start(settings, load):
    with pytest.raises(Exception, match="UMOJA_SECRET_KEY") as error:
        load("app.py")
    assert type(error.value).__name__ == "SettingsError"


@pytest.fixture
def visit(settings, load, monkeypatch):
    """Start the app with these settings, and give Halima a password."""

    def visit(**env):
        monkeypatch.setenv("UMOJA_SECRET_KEY", KEY)
        for name, value in env.items():
            monkeypatch.setenv(name, value)
        app = load("app.py")
        db = app.database.connect(env.get("UMOJA_DATABASE", "umoja.db"))
        app.database.set_login(db, HALIMA, cheap_hash(), "member")
        db.close()
        return TestClient(app.app, base_url="https://testserver", follow_redirects=False)

    return visit


def log_in(client, phone=HALIMA, password=PASSWORD):
    page = BeautifulSoup(client.get("/login").text, "html.parser")
    word = page.select_one('input[name="csrf"]')["value"]
    return client.post("/login", data={"phone": phone, "password": password, "csrf": word})


def test_the_database_setting_is_used(visit, tmp_path):
    path = tmp_path / "somewhere" / "other.db"
    path.parent.mkdir()
    client = visit(UMOJA_DATABASE=str(path))
    assert path.exists(), "the app didn't make its database where UMOJA_DATABASE says"
    assert log_in(client).status_code == 303


def test_a_login_survives_a_restart(visit):
    before = visit()
    assert log_in(before).status_code == 303
    after = visit()
    after.cookies = before.cookies
    assert after.get("/").status_code == 200
    changed = visit(UMOJA_SECRET_KEY="another-key-for-tests-0123456789abcdef")
    changed.cookies = before.cookies
    assert changed.get("/").status_code == 303, "with a new key the old cookies must be worth nothing"


def test_https_makes_the_cookie_secure(visit):
    assert "secure" not in log_in(visit()).headers["set-cookie"].lower()
    assert "secure" in log_in(visit(UMOJA_HTTPS="yes")).headers["set-cookie"].lower()


def ours(caplog):
    return [(r.levelno, r.getMessage()) for r in caplog.records if r.name == "umoja"]


def test_the_log_says_who_came_in(visit, caplog):
    caplog.set_level(logging.INFO)
    log_in(visit())
    assert ours(caplog) == [(logging.INFO, "member 5 logged in")]


def test_the_log_keeps_secrets(visit, caplog):
    caplog.set_level(logging.DEBUG)
    client = visit()
    log_in(client, password="a wrong password")
    log_in(client, phone="my secret password", password="0700000105")
    assert ours(caplog) == [
        (logging.WARNING, "wrong login for *******105"),
        (logging.WARNING, "wrong login for (not a number)"),
    ]


def test_kata_tidy_log(load):
    tidy_log = load("kata.py").tidy_log
    assert tidy_log("wrong login for 0700000105") == "wrong login for *******105"
    assert tidy_log("254700000105, +254110000106.") == "*******105, *******106."
    assert tidy_log("order 90700000105 of 2026-12-24, KES 12500") == "order 90700000105 of 2026-12-24, KES 12500"
    assert tidy_log("07000001055") == "07000001055"
