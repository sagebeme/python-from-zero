"""Day 70: Fill In the Form."""

import pytest
from bs4 import BeautifulSoup
from fastapi.testclient import TestClient

TAKEN = ["0700000101"]
BAD_PHONE = "A phone number has 10 digits and starts with 07 or 01."


@pytest.fixture
def app(load):
    return load("app.py")


@pytest.fixture
def client(app):
    return TestClient(app.app, follow_redirects=False)


def soup(response):
    return BeautifulSoup(response.text, "html.parser")


def test_good_answers_have_no_mistakes(load):
    find_mistakes = load("checks.py").find_mistakes
    assert find_mistakes("Juma Ali", "0700000113", TAKEN) == {}
    assert find_mistakes(" Juma Ali ", " 0110000113 ", TAKEN) == {}, "spaces around it are not a mistake"


def test_name_mistakes(load):
    find_mistakes = load("checks.py").find_mistakes
    assert find_mistakes("   ", "0700000113", TAKEN) == {"name": "Please type a name."}
    assert find_mistakes("J" * 60, "0700000113", TAKEN) == {}
    assert find_mistakes("J" * 61, "0700000113", TAKEN) == {"name": "That name is too long: 60 letters at most."}


@pytest.mark.parametrize("phone", ["", "070000011", "07000001134", "0800000113", "07oo000113", "+254700000113"])
def test_phone_mistakes(load, phone):
    assert load("checks.py").find_mistakes("Juma Ali", phone, TAKEN) == {"phone": BAD_PHONE}


def test_a_number_we_have_and_two_mistakes_at_once(load):
    find_mistakes = load("checks.py").find_mistakes
    assert find_mistakes("Juma Ali", "0700000101", TAKEN) == {"phone": "We already have a member with this number."}
    assert find_mistakes("", "", TAKEN) == {"name": "Please type a name.", "phone": BAD_PHONE}


def test_the_form_has_a_labelled_phone_box(client):
    form = soup(client.get("/join")).form
    box = form.select_one('input[name="phone"]')
    assert box, 'there is no <input name="phone">'
    assert form.select_one(f'label[for="{box.get("id")}"]'), "the label's `for` must be the same as the box's `id`"


def test_a_good_form_redirects_and_adds(client, app):
    response = client.post("/join", data={"name": " Juma Ali ", "phone": "0700000113"})
    assert response.status_code == 303, f"expected a redirect, got {response.status_code}: {response.text[:200]}"
    assert response.headers["location"] == "/"
    assert app.book.MEMBERS[-1] == {"name": "Juma Ali", "phone": "0700000113"}
    assert "Juma Ali" in client.get("/").text


def test_mistakes_keep_what_was_typed(client, app):
    response = client.post("/join", data={"name": "Juma Ali", "phone": "0700"})
    assert response.status_code == 422
    page = soup(response)
    assert page.select_one("#name")["value"] == "Juma Ali", "nobody likes to type it all again"
    assert page.select_one('input[name="phone"]')["value"] == "0700"
    assert BAD_PHONE in page.get_text()
    assert len(app.book.MEMBERS) == 3, "a member with a mistake was added"


def test_an_empty_form_is_a_page_not_a_wall_of_json(client):
    response = client.post("/join", data={"name": "", "phone": ""})
    assert response.status_code == 422
    assert "Please type a name." in soup(response).get_text(), "give both fields a default: Form()] = \"\""


def test_the_same_form_twice_adds_one_member(client, app):
    for _ in range(2):
        client.post("/join", data={"name": "Juma Ali", "phone": "0700000113"})
    assert len(app.book.MEMBERS) == 4


def test_kata_what_the_browser_sends(load):
    read_form = load("kata.py").read_form
    assert read_form("name=Juma+Ali&phone=0700000113") == {"name": "Juma Ali", "phone": "0700000113"}
    assert read_form("name=Ouma+%26+Sons&note=1%2B1%3D2") == {"name": "Ouma & Sons", "note": "1+1=2"}
    assert read_form("name=") == {"name": ""}
    assert read_form("") == {}
