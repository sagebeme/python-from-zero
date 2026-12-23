"""Day 78, the project: The Chama's Website."""

import hashlib
import shutil
from contextlib import closing
from datetime import date
from importlib import import_module
from pathlib import Path

import pytest
from bs4 import BeautifulSoup
from fastapi.testclient import TestClient

SECRET = "a-callback-secret-for-tests-0123456789"
PASSWORD = "my goat eats blue maize"
ATIENO, HALIMA = "0700000101", "0700000105"
GOOD = {"member_id": 4, "paid_on": "2026-12-12", "amount": "500", "kind": "contribution", "code": ""}


def cheap_hash():
    """The password's hash with very little work, so that the tests are fast. The costs are in the text."""
    key = hashlib.scrypt(PASSWORD.encode(), salt=b"salt" * 4, n=16, r=8, p=1)
    return f"scrypt$16$8$1${(b'salt' * 4).hex()}${key.hex()}"


@pytest.fixture
def app(load, monkeypatch):
    for name in ("UMOJA_DATABASE", "UMOJA_HTTPS", "UMOJA_MPESA_URL", "UMOJA_OUR_URL"):
        monkeypatch.delenv(name, raising=False)
    monkeypatch.setenv("UMOJA_SECRET_KEY", "a-key-for-tests-only-0123456789abcdef")
    monkeypatch.setenv("UMOJA_CALLBACK_SECRET", SECRET)
    app = load("app.py")
    stored = cheap_hash()
    with closing(app.database.connect("umoja.db")) as db:
        app.database.set_login(db, ATIENO, stored, "treasurer")
        app.database.set_login(db, HALIMA, stored, "member")
    return app


@pytest.fixture
def db(app):
    with closing(app.database.connect("umoja.db")) as db:
        yield db


def soup(response):
    return BeautifulSoup(response.text, "html.parser")


@pytest.fixture
def visit(app):
    """A browser. With a phone number: logged in. It puts the csrf word in every form it sends."""

    class Browser(TestClient):
        word = ""

        def send_form(self, address, **fields):
            return self.post(address, data={"csrf": self.word, **fields})

        def log_in(self, phone, password=PASSWORD):
            self.word = soup(self.get("/login")).select_one('input[name="csrf"]')["value"]
            response = self.send_form("/login", phone=phone, password=password)
            if response.status_code == 303:
                boxes = soup(self.get("/")).select('input[name="csrf"]')
                assert boxes, "GET / shows no page with a form. Start with that route"
                self.word = boxes[0]["value"]
            return response

    def visit(phone=None):
        browser = Browser(app.app, follow_redirects=False)
        if phone:
            browser.log_in(phone)
        return browser

    return visit


def new_payments(db, member_id=None):
    rows = db.execute("SELECT member_id, paid_on, amount, kind, code FROM payments WHERE id > 35 ORDER BY id")
    return [tuple(row) for row in rows if member_id in (None, row["member_id"])]


# savings.py


def test_strangers_see_nothing(visit, db):
    stranger = visit()
    for address in ("/", "/members/5", "/treasurer"):
        response = stranger.get(address)
        assert (response.status_code, response.headers.get("location")) == (303, "/login"), address
    stranger.get("/login")
    assert stranger.post("/treasurer/payments", data=GOOD).status_code in (303, 403)
    assert new_payments(db) == []


def test_my_own_page(visit):
    page = soup(visit(HALIMA).get("/"))
    assert page.h1.get_text(strip=True) == "Halima Yusuf"
    assert "KES 1,500" in page.main.get_text()
    assert len(page.select("tbody tr")) == 3
    assert not page.select('a[href="/treasurer"]')


def test_nobody_elses_page(visit):
    halima = visit(HALIMA)
    assert halima.get("/members/5").status_code == 200
    there, not_there = halima.get("/members/4"), halima.get("/members/99")
    assert there.status_code == not_there.status_code == 403
    assert "This page belongs to another member." in soup(there).get_text()
    assert there.text == not_there.text, "the answer tells who exists"


def test_the_treasurer_sees_every_page(visit):
    atieno = visit(ATIENO)
    page = atieno.get("/members/4")
    assert page.status_code == 200
    assert "Kevin Mutua" in page.text
    assert not soup(page).select('form[action="/pay"]'), "pass me= and member=: she can't pay as Kevin"
    assert atieno.get("/members/99").status_code == 404


@pytest.fixture
def mpesa(app):
    """The pretend M-Pesa, running, with the website pointed at it."""
    pretend = import_module("pretend_mpesa").PretendMpesa(port=0)
    good = app.app.state.settings
    app.app.state.settings = type(good)(good.secret_key, SECRET, mpesa_url=pretend.url)
    yield pretend
    pretend.close()


def callbacks(choice, question):
    return import_module("pretend_mpesa").callbacks_for(choice, question)


def test_pay_and_count_once(visit, mpesa, db):
    halima = visit(HALIMA)
    response = halima.send_form("/pay", amount=700)
    assert (response.status_code, response.headers.get("location")) == (303, "/"), response.text[:300]
    question = mpesa.questions.get(timeout=5)
    assert (question["PhoneNumber"], question["Amount"]) == ("254700000105", 700)
    assert "waiting" in halima.get("/").text
    assert new_payments(db) == []
    for body in callbacks("t", question):
        answer = visit().post(question["CallBackURL"].removeprefix("http://127.0.0.1:8000"), json=body)
        assert (answer.status_code, answer.json()) == (200, {"ResultCode": 0, "ResultDesc": "Accepted"})
    assert [(row[0], row[2], row[3]) for row in new_payments(db)] == [(5, 700, "contribution")]
    assert "KES 2,200" in halima.get("/").text


def test_nobody_pays_as_somebody_else(visit, mpesa, db):
    response = visit(HALIMA).send_form("/pay", amount=700, member_id=4)
    assert response.status_code == 303
    assert db.execute("SELECT member_id FROM mpesa_requests").fetchone()[0] == 5, "take the member from the login"


def test_a_wrong_amount_goes_to_the_treasurer(visit, mpesa, db):
    visit(HALIMA).send_form("/pay", amount=700)
    question = mpesa.questions.get(timeout=5)
    [body] = callbacks("w", question)
    visit().post(f"/mpesa/callback/{SECRET}", json=body)
    assert new_payments(db) == []
    page = soup(visit(ATIENO).get("/treasurer"))
    assert "Please look at these" in page.get_text(), "treasurer.html needs to_check"
    assert "KES 700" in page.get_text()


def test_a_stranger_can_not_send_a_callback(visit, app, db):
    import_module("payments").save_request(db, "ws_CO_1", 5, 500)
    body = import_module("pretend_mpesa").paid_callback("ws_CO_1", 500, "254700000105", "TA94K7QX2M")
    answer = visit().post("/mpesa/callback/guess", json=body)
    assert (answer.status_code, answer.json()) == (200, {"ResultCode": 0, "ResultDesc": "Accepted"})
    assert new_payments(db) == []


def test_pay_needs_the_csrf_word(visit, mpesa):
    halima = visit(HALIMA)
    assert halima.post("/pay", data={"amount": 700}).status_code == 403
    assert mpesa.questions.empty()


def test_when_mpesa_is_down(visit, mpesa, db):
    halima = visit(HALIMA)
    mpesa.close()
    response = halima.send_form("/pay", amount=700)
    assert response.status_code == 502
    assert "Nothing was paid." in soup(response).get_text()
    assert db.execute("SELECT COUNT(*) FROM mpesa_requests").fetchone()[0] == 0


# treasurer.py

TODAY = date(2026, 12, 24)


def check(load, **changes):
    fields = {"paid_on": "2026-12-24", "amount": "500", "kind": "fine", "code": "TLC4K7QX2N", **changes}
    return load("treasurer.py").find_mistakes(**fields, today=TODAY)


def test_no_mistakes(load):
    assert check(load) == {}
    assert check(load, code="") == {}


@pytest.mark.parametrize(
    ("field", "value", "message"),
    [
        ("paid_on", "", "Please choose a date."),
        ("paid_on", "2026-02-30", "Please choose a date."),
        ("paid_on", "2026-12-25", "That day hasn't come yet."),
        ("amount", "", "Type whole shillings, 1 or more."),
        ("amount", "0", "Type whole shillings, 1 or more."),
        ("amount", "-50", "Type whole shillings, 1 or more."),
        ("amount", "49.50", "Type whole shillings, 1 or more."),
        ("kind", "gift", "Please choose what it's for."),
        ("code", "tlc4k7qx2n", "An M-Pesa code has 10 capital letters and digits."),
        ("code", "TLC4", "An M-Pesa code has 10 capital letters and digits."),
    ],
)
def test_one_mistake(load, field, value, message):
    assert check(load, **{field: value}) == {field: message}


def test_the_treasurers_page(visit):
    page = visit(ATIENO).get("/treasurer")
    assert page.status_code == 200
    rows = [" ".join(row.get_text(" ").split()) for row in soup(page).select("tbody tr")]
    assert len(rows) == 12
    assert "Kevin Mutua KES 1,000" in rows


def test_the_treasurers_page_is_closed_to_members(visit, db):
    halima = visit(HALIMA)
    assert halima.get("/treasurer").status_code == 403
    assert halima.send_form("/treasurer/payments", **GOOD).status_code == 403
    assert new_payments(db) == []


def test_write_a_payment_in_the_book(visit, db):
    atieno = visit(ATIENO)
    response = atieno.send_form("/treasurer/payments", **GOOD)
    assert (response.status_code, response.headers.get("location")) == (303, "/treasurer"), response.text[:300]
    assert atieno.send_form("/treasurer/payments", **{**GOOD, "kind": "fine", "code": "TA94K7QX2M"}).status_code == 303
    assert new_payments(db) == [
        (4, "2026-12-12", 500, "contribution", None),
        (4, "2026-12-12", 500, "fine", "TA94K7QX2M"),
    ]


def test_mistakes_keep_what_was_typed(visit, db):
    response = visit(ATIENO).send_form("/treasurer/payments", **{**GOOD, "amount": "five", "code": "TA94K7QX2M"})
    assert response.status_code == 422
    page = soup(response)
    assert "Type whole shillings, 1 or more." in page.get_text()
    assert page.select_one("#amount")["value"] == "five"
    assert page.select_one("#code")["value"] == "TA94K7QX2M"
    assert new_payments(db) == []


def test_the_same_code_twice(visit, db):
    response = visit(ATIENO).send_form("/treasurer/payments", **{**GOOD, "code": "TLC4K7QX2M"})
    assert response.status_code == 422
    assert "This M-Pesa code is in the book already." in soup(response).get_text()
    assert new_payments(db) == []


def test_a_forged_payment(visit, db):
    assert visit(ATIENO).post("/treasurer/payments", data=GOOD).status_code == 403
    assert new_payments(db) == []


def test_guessing_passwords_stops(visit, app):
    assert visit(HALIMA).get("/").status_code == 200
    guesser = visit()
    answers = [guesser.log_in(HALIMA, f"guess number {n}").status_code for n in range(6)]
    assert answers == [401] * 5 + [429]
    assert guesser.log_in(HALIMA).status_code == 429, "even the right password has to wait now"


# test_website.py: your tests must pass on our website, and notice when we break it

good_website = []  # how your tests did on the good website: asked once, then remembered


@pytest.mark.parametrize(
    ("what", "changes"),
    [
        ("everybody's savings are 0", [("database.py", "SELECT COALESCE(SUM(amount), 0)", "SELECT 0")]),
        ("members can open each other's page", [("savings.py", 'me["role"] != "treasurer" and', "False and")]),
        (
            "a repeated callback counts again",
            [
                ("payments.py", " AND status = 'waiting'", ""),
                ("schema.sql", "code TEXT UNIQUE", "code TEXT"),
            ],
        ),
    ],
)
def test_your_tests_notice(run, work, what, changes):
    solution = Path(__file__).parent / "solution"
    for name in ("savings.py", "treasurer.py"):
        shutil.copy(solution / name, work / name)
    if not good_website:
        good_website.append(run("test_website.py", timeout=60))
    good = good_website[0]
    assert good.code == 0, f"Your tests should pass on a good website:\n{good.out[-1500:]}{good.err[-500:]}"
    for file, old, new in changes:
        text = (work / file).read_text(encoding="utf-8")
        assert old in text, f"{file} has been changed, so this test can't break it"
        (work / file).write_text(text.replace(old, new), encoding="utf-8")
    assert run("test_website.py", timeout=60).code != 0, f"We broke the website ({what}), and your tests still passed"


def test_kata_receipt(load):
    receipt = load("kata.py").receipt
    assert receipt("Halima Yusuf", 1500, "contribution", "2026-12-05") == (
        "Umoja received KES 1,500 from Halima Yusuf on 5 December 2026 (contribution). Asante!"
    )
    assert receipt("Kevin Mutua", 50, "fine", "2027-01-09") == (
        "Umoja received KES 50 from Kevin Mutua on 9 January 2027 (fine). Asante!"
    )
