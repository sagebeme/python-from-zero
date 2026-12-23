"""Day 56: Ask It Questions."""

import sqlite3
from contextlib import closing

import pytest

PAYMENTS = [
    # member_id, paid_on, amount, kind
    (2, "2026-02-14", 500, "contribution"),
    (1, "2026-02-14", 500, "contribution"),
    (1, "2026-02-14", 50, "fine"),
    (1, "2026-01-10", 700, "contribution"),
    (3, "2026-03-14", 50, "fine"),
    (3, "2026-02-14", 100, "fine"),
    (2, "2026-03-15", 50, "fine"),
    (1, "2026-03-14", 100, "fine"),
    (1, "2026-03-15", 100, "fine"),
]


@pytest.fixture
def db(work):
    with closing(sqlite3.connect(":memory:")) as connection:
        connection.executescript((work / "schema.sql").read_text(encoding="utf-8"))
        people = [("Atieno Odhiambo", "0700000101"), ("Ouma Okello", "0700000102"), ("Mary Ng'ang'a", "0700000199")]
        connection.executemany("INSERT INTO members (name, phone) VALUES (?, ?)", people)
        connection.executemany("INSERT INTO payments (member_id, paid_on, amount, kind) VALUES (?, ?, ?, ?)", PAYMENTS)
        yield connection


def test_payments_of(load, db):
    payments_of = load("questions.py").payments_of
    assert payments_of(db, 1) == [
        ("2026-01-10", "contribution", 700),
        ("2026-02-14", "contribution", 500),
        ("2026-02-14", "fine", 50),
        ("2026-03-14", "fine", 100),
        ("2026-03-15", "fine", 100),
    ]
    assert payments_of(db, 99) == [], "a member without payments gives an empty list"


def test_biggest(load, db):
    biggest = load("questions.py").biggest
    assert biggest(db, "contribution", 2) == [(1, 700), (1, 500)]
    assert biggest(db, "contribution", 10) == [(1, 700), (1, 500), (2, 500)]
    assert biggest(db, "fine", 3) == [(1, 100), (1, 100), (3, 100)]


def test_total_by_kind(load, db):
    total_by_kind = load("questions.py").total_by_kind
    assert total_by_kind(db, "2026-01-01", "2026-12-31") == {"contribution": 1700, "fine": 450}
    assert total_by_kind(db, "2026-03-14", "2026-03-15") == {"fine": 300}, "both the first and the last day count"
    assert total_by_kind(db, "2025-01-01", "2025-12-31") == {}


def test_values_go_in_through_placeholders(load, db):
    questions = load("questions.py")
    assert questions.biggest(db, "fine' OR '1'='1", 10) == [], "text from outside became part of the SQL. Use ?"
    assert questions.total_by_kind(db, "2099-01-01", "2099-12-31' OR '1'='1") == {}, "the text became SQL. Use ?"


def test_the_program(run):
    lines = run("questions.py").ok().lines
    assert "2026-12-12  contribution  KES    500" in lines
    assert "contribution  KES 17,500" in lines
    assert "fine          KES    450" in lines


def test_fix_me_still_finds_members(load, db):
    find_phone = load("fix_me.py").find_phone
    assert find_phone(db, "Ouma Okello") == [("Ouma Okello", "0700000102")]
    assert find_phone(db, "Mary Ng'ang'a") == [("Mary Ng'ang'a", "0700000199")], "a name may have an apostrophe"


def test_fix_me_gives_nothing_away(load, db):
    find_phone = load("fix_me.py").find_phone
    assert find_phone(db, "x' OR '1'='1") == [], "nobody has that name, so nothing should come back"


def test_kata_often_fined(load, db):
    often_fined = load("kata.py").often_fined
    assert often_fined(db, 2) == [(1, 3), (3, 2)]
    assert often_fined(db, 1) == [(1, 3), (3, 2), (2, 1)]
    assert often_fined(db, 4) == []
