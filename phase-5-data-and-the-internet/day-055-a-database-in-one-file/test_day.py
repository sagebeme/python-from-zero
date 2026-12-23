"""Day 55: A Database in One File."""

import sqlite3
from contextlib import closing

import pytest


@pytest.fixture
def book(load):
    return load("book.py")


@pytest.fixture
def db(work):
    """A database file with the tables in it, made by the test and not by your make_tables."""
    with closing(sqlite3.connect(work / "test.db")) as connection:
        connection.executescript((work / "schema.sql").read_text(encoding="utf-8"))
        yield connection


def saved(work):
    """What a second program sees in the file: only what was committed."""
    with closing(sqlite3.connect(work / "test.db")) as other:
        return other.execute("SELECT name, phone FROM members ORDER BY id").fetchall()


def test_make_tables(book):
    with closing(sqlite3.connect(":memory:")) as db:
        book.make_tables(db)
        tables = {name for (name,) in db.execute("SELECT name FROM sqlite_schema WHERE type = 'table'")}
        assert {"members", "payments"} <= tables, "make_tables should run everything in schema.sql"
        db.execute("INSERT INTO members (name, phone) VALUES ('Halima Yusuf', '0700000105')")
        book.make_tables(db)
        assert db.execute("SELECT count(*) FROM members").fetchone() == (1,), "the second time, the member was lost"


def test_add_member_returns_the_id(book, db):
    assert book.add_member(db, "Halima Yusuf", "0700000105") == 1
    assert book.add_member(db, "Kevin Mutua", "0700000104") == 2


def test_add_member_is_saved_for_good(book, db, work):
    book.add_member(db, "Halima Yusuf", "0700000105")
    assert saved(work) == [("Halima Yusuf", "0700000105")], "another program can't see the member. Did you commit?"


def test_a_name_with_an_apostrophe(book, db, work):
    book.add_member(db, "Mary Ng'ang'a", "0700000199")
    assert saved(work) == [("Mary Ng'ang'a", "0700000199")]


def test_the_same_phone_twice_is_refused(book, db):
    book.add_member(db, "Halima Yusuf", "0700000105")
    with pytest.raises(sqlite3.IntegrityError):
        book.add_member(db, "Somebody Else", "0700000105")


def test_all_members(book, db):
    assert book.all_members(db) == []
    db.execute("INSERT INTO members (id, phone, name) VALUES (7, '0700000107', 'Baraka Mwangi')")
    db.execute("INSERT INTO members (id, phone, name) VALUES (2, '0700000102', 'Ouma Okello')")
    assert book.all_members(db) == [(2, "Ouma Okello", "0700000102"), (7, "Baraka Mwangi", "0700000107")]


def test_import_members(book, db, work):
    assert book.import_members(db, "members.csv") == 12
    rows = saved(work)
    assert len(rows) == 12, "another program can't see the 12 members. Did you commit?"
    assert rows[4] == ("Halima Yusuf", "0700000105"), "the phone number should keep its first 0"


def test_the_program_can_run_twice(run):
    first, second = run("book.py").ok(), run("book.py").ok()
    assert "Members added: 12" in first.out
    assert "Members added" not in second.out
    assert len(second.lines) == 12


def test_kata_shopping_list(load):
    with closing(load("kata.py").shopping_list([("Tea", 180), ("Sugar", 210), ("Tea", 180)])) as db:
        rows = db.execute("SELECT item, price FROM shopping").fetchall()
        assert rows == [("Tea", 180), ("Sugar", 210), ("Tea", 180)]
        with pytest.raises(sqlite3.IntegrityError):
            db.execute("INSERT INTO shopping (item, price) VALUES ('Milk', NULL)")
