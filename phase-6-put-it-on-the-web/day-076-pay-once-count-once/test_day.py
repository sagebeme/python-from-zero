"""Day 76: Pay Once, Count Once."""

import json
import random
from concurrent.futures import ThreadPoolExecutor
from contextlib import closing
from datetime import date, datetime, timedelta
from importlib import import_module

import pytest
from fastapi.testclient import TestClient

SECRET = "a-secret-for-tests-only-0123456789abcdef"
ACCEPTED = {"ResultCode": 0, "ResultDesc": "Accepted"}
DAY = date(2027, 1, 9)
PHONE = "254700000105"


@pytest.fixture
def payments(load):
    """payments.py, with a new umoja.db in which we've asked Halima (5) for KES 500 as "ws_CO_1"."""
    payments = load("payments.py")
    database = import_module("database")
    database.create_if_missing("umoja.db")
    with closing(database.connect("umoja.db")) as db:
        payments.save_request(db, "ws_CO_1", 5, 500)
    return payments


@pytest.fixture
def db(payments):
    with closing(import_module("database").connect("umoja.db")) as db:
        yield db


def new_payments(db):
    """What was added since the sample data: (member_id, amount, kind, code) for each."""
    rows = db.execute("SELECT member_id, amount, kind, code FROM payments WHERE id > 35 ORDER BY id")
    return [tuple(row) for row in rows]


def status(db, checkout_id="ws_CO_1"):
    row = db.execute("SELECT status FROM mpesa_requests WHERE checkout_id = ?", (checkout_id,)).fetchone()
    return row["status"]


def paid(checkout_id="ws_CO_1", amount=500, receipt="TA94K7QX2M"):
    return import_module("pretend_mpesa").paid_callback(checkout_id, amount, PHONE, receipt)


def failed(checkout_id="ws_CO_1"):
    return import_module("pretend_mpesa").failed_callback(checkout_id)


# Reading a callback


def test_read_a_paid_callback(payments):
    for _ in range(10):  # the items come in another order each time
        assert payments.read_callback(paid()) == payments.Callback("ws_CO_1", True, 500, "TA94K7QX2M")


def test_read_a_failed_callback(payments):
    assert payments.read_callback(failed()) == payments.Callback("ws_CO_1", False, None, None)


def test_the_result_code_may_be_text_and_the_body_too(payments):
    body = paid()
    body["Body"]["stkCallback"]["ResultCode"] = "0"
    assert payments.read_callback(json.dumps(body)).paid is True
    body["Body"]["stkCallback"]["ResultCode"] = "1032"
    assert payments.read_callback(json.dumps(body).encode()).paid is False


@pytest.mark.parametrize("body", [None, [], {}, "hello", 5, {"Body": None}, {"Body": {"stkCallback": {}}}])
def test_not_a_callback(payments, body):
    with pytest.raises(ValueError):
        payments.read_callback(body)


# The rules


def tell(payments, db, body):
    return payments.record_callback(db, payments.read_callback(body), DAY)


def test_a_good_payment_counts(payments, db):
    assert tell(payments, db, paid()) == "paid"
    assert new_payments(db) == [(5, 500, "contribution", "TA94K7QX2M")]
    assert status(db) == "paid"
    assert db.execute("SELECT paid_on FROM payments ORDER BY id DESC").fetchone()[0] == "2027-01-09"


def test_never_twice(payments, db):
    assert [tell(payments, db, paid()) for _ in range(3)] == ["paid", "repeated", "repeated"]
    assert len(new_payments(db)) == 1


@pytest.mark.parametrize("amount", [499, 501, 5, 0, None])
def test_never_with_a_wrong_amount(payments, db, amount):
    assert tell(payments, db, paid(amount=amount)) == "check"
    assert (new_payments(db), status(db)) == ([], "check")
    assert tell(payments, db, paid()) == "repeated", "a person must look first"
    assert new_payments(db) == []


def test_never_when_it_failed(payments, db):
    assert tell(payments, db, failed()) == "failed"
    assert (new_payments(db), status(db)) == ([], "failed")


def test_a_late_failure_does_not_undo_a_payment(payments, db):
    assert [tell(payments, db, body) for body in (paid(), failed())] == ["paid", "repeated"]
    assert (len(new_payments(db)), status(db)) == (1, "paid")


def test_a_payment_we_never_asked_for(payments, db):
    assert tell(payments, db, paid("ws_CO_other")) == "unknown"
    assert new_payments(db) == []


def test_a_receipt_that_is_in_the_book_already(payments, db):
    """Mama Atieno typed Halima's message TLC4K7QX2M in by hand. Then the callback for it comes."""
    assert tell(payments, db, paid(receipt="TLC4K7QX2M")) == "check"
    assert (new_payments(db), status(db)) == ([], "check")


def test_a_payment_without_a_receipt(payments, db):
    assert tell(payments, db, paid(receipt=None)) == "check"
    assert new_payments(db) == []


@pytest.mark.parametrize("seed", range(20))
def test_the_rules_hold_in_any_order(payments, db, seed):
    """Three requests, and thirty callbacks for them in a random order, many repeated. After each one we check."""
    dice = random.Random(seed)
    asked = {"ws_CO_1": 500, "ws_CO_2": 200, "ws_CO_3": 1000}
    for checkout_id in ("ws_CO_2", "ws_CO_3"):
        payments.save_request(db, checkout_id, 4, asked[checkout_id])
    first = {}
    for _ in range(30):
        checkout_id = dice.choice(list(asked))
        good = paid(checkout_id, asked[checkout_id], f"RECEIPT{checkout_id[-1]}00")
        wrong = paid(checkout_id, 1, "WRONG00000")
        kind, body = dice.choice([("paid", good), ("check", wrong), ("failed", failed(checkout_id))])
        assert tell(payments, db, body) == ("repeated" if checkout_id in first else kind)
        first.setdefault(checkout_id, kind)
        counted = sorted(amount for _, amount, _, _ in new_payments(db))
        assert counted == sorted(asked[c] for c, k in first.items() if k == "paid")


def test_eight_callbacks_at_the_same_moment(payments, db):
    connect = import_module("database").connect
    body = paid()

    def one(_):
        with closing(connect("umoja.db")) as own:
            return tell(payments, own, body)

    with ThreadPoolExecutor(8) as pool:
        outcomes = sorted(pool.map(one, range(8)))
    assert outcomes == ["paid"] + ["repeated"] * 7
    assert len(new_payments(db)) == 1


# The website


@pytest.fixture
def client(payments, load, monkeypatch):
    monkeypatch.setenv("UMOJA_CALLBACK_SECRET", SECRET)
    return TestClient(load("app.py").app, follow_redirects=False)


def test_the_callback_route(client, db):
    response = client.post(f"/mpesa/callback/{SECRET}", json=paid())
    assert (response.status_code, response.json()) == (200, ACCEPTED)
    assert new_payments(db) == [(5, 500, "contribution", "TA94K7QX2M")]
    assert client.post(f"/mpesa/callback/{SECRET}", json=paid()).json() == ACCEPTED
    assert len(new_payments(db)) == 1


def test_a_stranger_gets_the_same_answer_and_changes_nothing(client, db):
    for secret in ("guess", "é", SECRET[:-1]):
        response = client.post(f"/mpesa/callback/{secret}", json=paid())
        assert (response.status_code, response.json()) == (200, ACCEPTED)
    assert (new_payments(db), status(db)) == ([], "waiting")


def test_nonsense_is_answered_too(client):
    for body in ({}, [], "hello", None, paid("ws_CO_unknown")):
        response = client.post(f"/mpesa/callback/{SECRET}", json=body)
        assert (response.status_code, response.json()) == (200, ACCEPTED), f"the body was {body!r}"


def test_from_the_form_to_the_book(client, db, monkeypatch):
    """The website, the pretend M-Pesa (a real little server) and the callback, all together."""
    pretend_mpesa, app = import_module("pretend_mpesa"), import_module("app")
    pretend = pretend_mpesa.PretendMpesa(port=0)
    monkeypatch.setattr(app, "settings", app.read_settings(
        {"UMOJA_CALLBACK_SECRET": SECRET, "UMOJA_MPESA_URL": pretend.url}
    ))  # fmt: skip
    try:
        assert client.post("/pay", data={"member_id": 7, "amount": 300}).status_code == 303
        question = pretend.questions.get(timeout=5)
    finally:
        pretend.close()
    assert (question["PhoneNumber"], question["Amount"]) == ("254700000107", 300)
    assert "waiting" in client.get("/").text
    assert new_payments(db) == [], "nothing is paid yet when M-Pesa has only been asked"
    for callback in pretend_mpesa.callbacks_for("t", question):
        client.post(question["CallBackURL"].removeprefix("http://127.0.0.1:8000"), json=callback)
    assert [row[:3] for row in new_payments(db)] == [(7, 300, "contribution")]


def test_kata_forgotten(load):
    forgotten = load("kata.py").forgotten
    now = datetime(2027, 1, 9, 14, 0)
    waiting = {
        "a": now - timedelta(minutes=11),
        "b": now - timedelta(minutes=2),
        "c": now - timedelta(hours=3),
        "d": now - timedelta(minutes=10),
    }
    assert forgotten(waiting, now) == ["c", "a"]
    assert forgotten({}, now) == []
