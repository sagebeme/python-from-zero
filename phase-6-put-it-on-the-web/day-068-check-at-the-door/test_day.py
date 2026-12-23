"""Day 68: Check at the Door."""

import pytest
from fastapi.testclient import TestClient

GOOD = {"member_id": 5, "amount": 500, "kind": "contribution", "code": "TLC4K7QX2M"}


@pytest.fixture
def app(load):
    return load("app.py")


@pytest.fixture
def client(app):
    return TestClient(app.app)


def test_a_good_payment_is_recorded(client, app):
    response = client.post("/payments", json=GOOD)
    assert response.status_code == 201, response.text
    assert response.json() == {"id": 1, **GOOD}
    assert app.PAYMENTS == [{"id": 1, **GOOD}]


def test_payments_are_numbered(client):
    numbers = [client.post("/payments", json={**GOOD, "code": None}).json().get("id") for _ in range(3)]
    assert numbers == [1, 2, 3]


def test_the_code_may_be_left_out(client):
    response = client.post("/payments", json={"member_id": 4, "amount": 50, "kind": "fine"})
    assert response.status_code == 201, response.text
    assert response.json()["code"] is None


@pytest.mark.parametrize(
    ("field", "value"),
    [
        ("amount", 0),
        ("amount", -500),
        ("amount", 500.5),
        ("amount", "five hundred"),
        ("kind", "gift"),
        ("code", "abc"),
        ("code", "TLC4K7QX2M9"),
        ("member_id", None),
    ],
)
def test_bad_values_are_refused(client, app, field, value):
    response = client.post("/payments", json={**GOOD, field: value})
    assert response.status_code == 422, f"{field}={value!r} got in, or the route is missing"
    assert response.json()["detail"][0]["loc"] == ["body", field]
    assert app.PAYMENTS == []


def test_a_missing_amount_is_refused(client):
    response = client.post("/payments", json={"member_id": 5, "kind": "contribution"})
    assert response.status_code == 422
    assert response.json()["detail"][0]["type"] == "missing"


def test_an_unknown_member_is_not_charged(client, app):
    response = client.post("/payments", json={**GOOD, "member_id": 99})
    assert response.status_code == 404
    assert response.json()["detail"] == "There is no member with that number."
    assert app.PAYMENTS == []


def test_a_member_without_the_phone_number(client):
    response = client.get("/members/5")
    assert response.status_code == 200
    assert response.json() == {"id": 5, "name": "Halima Yusuf"}, "only the id and the name may leave the app"


def test_no_such_member(client):
    response = client.get("/members/99")
    assert response.status_code == 404
    assert response.json()["detail"] == "There is no member with that number."


def test_kata_in_words(load):
    in_words = load("kata.py").in_words
    errors = [
        {"loc": ["body", "amount"], "msg": "Field required"},
        {"loc": ["body", "payments", 2, "kind"], "msg": "Not a kind"},
        {"loc": ["body"], "msg": "Not JSON"},
    ]
    assert in_words(errors) == ["amount: Field required", "payments.2.kind: Not a kind", "the whole form: Not JSON"]
    assert in_words([]) == []
