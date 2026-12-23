"""Day 67: Hello, Browser."""

import pytest
from fastapi.testclient import TestClient


@pytest.fixture
def client(load):
    return TestClient(load("app.py").app)


def get(client, address):
    response = client.get(address)
    assert response.status_code == 200, f"GET {address} answered {response.status_code}: {response.text}"
    return response.json()


def test_home(client):
    assert get(client, "/") == {"message": "Karibu Umoja!"}


def test_fines_adds_up(client):
    assert get(client, "/fines?late=2&absent=1") == {"total": 200}


def test_fines_left_out_count_as_zero(client):
    assert get(client, "/fines") == {"total": 0}
    assert get(client, "/fines?absent=3") == {"total": 300}


def test_fines_refuses_words(client):
    assert client.get("/fines?late=two").status_code == 422, "give `late` the type int, and FastAPI checks it"


def test_all_members(client):
    names = get(client, "/members")["members"]
    assert len(names) == 12
    assert names[4] == "Halima Yusuf"


def test_search_ignores_capitals(client):
    assert get(client, "/members?search=ot") == {"members": ["Otieno Ochieng", "Kiptoo Cheruiyot"]}
    assert get(client, "/members?search=HA") == {"members": ["Halima Yusuf", "Musa Hassan"]}
    assert get(client, "/members?search=xyz") == {"members": []}


def test_one_member(client):
    assert get(client, "/members/1") == {"number": 1, "name": "Atieno Odhiambo"}
    assert get(client, "/members/12") == {"number": 12, "name": "Musa Hassan"}


@pytest.mark.parametrize("number", [0, -1, 13])
def test_a_member_who_is_not_there(client, number):
    response = client.get(f"/members/{number}")
    assert response.status_code == 404
    assert response.json()["detail"] == "There is no member with that number."


def test_the_docs_page_knows_the_routes(client):
    paths = client.get("/openapi.json").json()["paths"]
    assert {"/", "/fines", "/members", "/members/{number}"} <= set(paths)


def test_kata_be_the_router(load):
    match = load("kata.py").match
    assert match("/members/{number}", "/members/5") == {"number": "5"}
    assert match("/{year}/{month}", "/2026/12") == {"year": "2026", "month": "12"}
    assert match("/fines", "/fines") == {}, "it fits, but there are no {names} to fill: an empty dictionary"
    assert match("/fines", "/members") is None
    assert match("/members/{number}", "/members") is None
    assert match("/members/{number}", "/members/5/payments") is None
    assert match("/members/{number}", "/members/") is None, "an empty piece doesn't fill a {name}"
