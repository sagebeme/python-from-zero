"""Day 71: Remember It."""

import sqlite3

import pytest
from bs4 import BeautifulSoup
from fastapi.testclient import TestClient


@pytest.fixture
def app(load):
    """The app. Each test runs in a new folder, so app.py makes a new umoja.db there."""
    return load("app.py")


@pytest.fixture
def client(app):
    return TestClient(app.app, follow_redirects=False)


@pytest.fixture
def db(app):
    connection = app.database.connect("umoja.db")
    yield connection
    connection.close()


def rows(response):
    assert response.status_code == 200, response.text[:300]
    page = BeautifulSoup(response.text, "html.parser")
    return [" ".join(row.get_text(" ").split()) for row in page.select("tbody tr")]


def test_get_db_lends_and_closes(app):
    lending = app.database.get_db()
    assert lending is not None, "get_db returns nothing: it needs a yield"
    connection = next(lending)
    assert connection.execute("SELECT COUNT(*) FROM members").fetchone()[0] == 12
    lending.close()  # what happens when the request is over, or went wrong
    with pytest.raises(sqlite3.ProgrammingError):
        connection.execute("SELECT 1")


def test_all_members_counts_only_contributions(app, db):
    members = app.database.all_members(db)
    savings = {member["name"]: member["savings"] for member in members}
    assert len(savings) == 12
    assert savings["Halima Yusuf"] == 1500
    assert savings["Kevin Mutua"] == 1000, "Kevin's fine of 50 isn't savings"
    assert [member["id"] for member in members] == list(range(1, 13))


def test_a_member_who_never_paid_is_in_the_list(app, db):
    app.database.add_member(db, "Juma Ali", "0700000113")
    last = app.database.all_members(db)[-1]
    assert (last["name"], last["savings"]) == ("Juma Ali", 0), "use LEFT JOIN, and COALESCE for the 0"


def test_find_member(app, db):
    assert app.database.find_member(db, 5)["name"] == "Halima Yusuf"
    assert app.database.find_member(db, 99) is None


def test_payments_newest_first(app, db):
    payments = app.database.payments_of(db, 4)
    assert [(p["paid_on"], p["amount"], p["kind"]) for p in payments] == [
        ("2026-12-12", 50, "fine"),
        ("2026-12-12", 500, "contribution"),
        ("2026-10-10", 500, "contribution"),
    ]


def test_add_member_is_saved_for_good(app, db):
    app.database.add_member(db, "Juma Ali", "0700000113")
    other = sqlite3.connect("umoja.db")
    names = [name for (name,) in other.execute("SELECT name FROM members WHERE phone = '0700000113'")]
    other.close()
    assert names == ["Juma Ali"], "another connection can't see the new member. Was it committed?"


def test_the_member_page(client):
    assert rows(client.get("/members/5"))[0] == "2026-12-12 contribution KES 500"
    assert client.get("/members/99").status_code == 404


def test_join_and_see_it_in_the_list(client):
    response = client.post("/join", data={"name": " Juma Ali ", "phone": "0700000113"})
    assert response.status_code == 303
    assert rows(client.get("/"))[-1] == "Juma Ali KES 0"


def test_a_number_we_have(client):
    response = client.post("/join", data={"name": "Juma Ali", "phone": "0700000101"})
    assert response.status_code == 422
    assert "We already have a member with this number." in response.text
    assert len(rows(client.get("/"))) == 12


def test_a_name_is_only_ever_data(client):
    nasty = "x'); DROP TABLE payments; --"
    client.post("/join", data={"name": nasty, "phone": "0700000113"})
    assert rows(client.get("/"))[-1] == f"{nasty} KES 0"
    assert rows(client.get("/members/5"))


def test_kata_who_missed(load, db):
    who_missed = load("kata.py").who_missed
    assert who_missed(db, "2026-11-14") == ["Kevin Mutua"]
    assert who_missed(db, "2026-12-12") == ["Musa Hassan"]
    assert who_missed(db, "2026-10-10") == []
    assert len(who_missed(db, "2027-01-09")) == 12
    db.execute("INSERT INTO payments (member_id, paid_on, amount, kind) VALUES (12, '2026-12-12', 100, 'fine')")
    assert who_missed(db, "2026-12-12") == ["Musa Hassan"], "a fine isn't a contribution"
