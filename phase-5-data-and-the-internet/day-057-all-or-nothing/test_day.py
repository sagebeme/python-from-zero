"""Day 57: All or Nothing."""

import sqlite3
from contextlib import closing

import pytest

HALIMA, KEVIN, NOBODY = "0700000105", "0700000104", "0700000199"


@pytest.fixture
def db(work):
    """A book with three members and four payments, in a file, so a second program can look at it too."""
    with closing(sqlite3.connect(work / "test.db")) as connection:
        connection.executescript((work / "schema.sql").read_text(encoding="utf-8"))
        people = [("Kevin Mutua", KEVIN), ("Halima Yusuf", HALIMA), ("Musa Hassan", "0700000112")]
        connection.executemany("INSERT INTO members (name, phone) VALUES (?, ?)", people)
        rows = [(1, "2026-11-14", 500, "contribution"), (1, "2026-11-14", 50, "fine"),
                (2, "2026-11-14", 500, "contribution"), (2, "2026-12-12", 500, "contribution"),
                (3, "2026-12-12", 100, "welfare")]  # fmt: skip
        connection.executemany("INSERT INTO payments (member_id, paid_on, amount, kind) VALUES (?, ?, ?, ?)", rows)
        connection.commit()
        yield connection


def january(work):
    """The payments of January 2027 that a second program sees: only what was committed."""
    with closing(sqlite3.connect(work / "test.db")) as other:
        question = "SELECT member_id, amount, kind FROM payments WHERE paid_on = '2027-01-09' ORDER BY id"
        return other.execute(question).fetchall()


def test_switch_on_rules(load, db):
    load("meeting.py").switch_on_rules(db)
    assert db.execute("PRAGMA foreign_keys").fetchone() == (1,), "the foreign keys are still switched off"
    with pytest.raises(sqlite3.IntegrityError):
        db.execute("INSERT INTO payments (member_id, paid_on, amount, kind) VALUES (99, '2027-01-09', 500, 'fine')")


def test_savings(load, db):
    savings = load("meeting.py").savings(db)
    assert ("Musa Hassan", 0) in savings, "a member without contributions should be there too, with 0"
    assert savings == [("Halima Yusuf", 1000), ("Kevin Mutua", 500), ("Musa Hassan", 0)]


def test_two_members_with_the_same_name(load, db):
    db.execute("INSERT INTO members (name, phone) VALUES ('Halima Yusuf', '0700000150')")
    savings = load("meeting.py").savings(db)
    assert sorted(savings)[:2] == [("Halima Yusuf", 0), ("Halima Yusuf", 1000)], "group by the id, not by the name"


def test_add_payment(load, db, work):
    add_payment = load("meeting.py").add_payment
    add_payment(db, "2027-01-09", (HALIMA, "contribution", 500))
    row = db.execute("SELECT member_id, paid_on, amount, kind FROM payments ORDER BY id DESC").fetchone()
    assert row == (2, "2027-01-09", 500, "contribution")
    assert january(work) == [], "add_payment shouldn't commit: record_meeting decides when to save"


def test_add_payment_for_nobody(load, db):
    with pytest.raises(ValueError, match=NOBODY):
        load("meeting.py").add_payment(db, "2027-01-09", (NOBODY, "contribution", 500))


def test_a_good_meeting_is_saved(load, db, work):
    record_meeting = load("meeting.py").record_meeting
    assert record_meeting(db, "2027-01-09", [(HALIMA, "contribution", 500), (KEVIN, "fine", 50)]) == 550
    assert january(work) == [(2, 500, "contribution"), (1, 50, "fine")], "a second program can't see the payments"


@pytest.mark.parametrize(
    ("wrong", "error"),
    [((NOBODY, "contribution", 500), ValueError), ((KEVIN, "fine", 0), sqlite3.IntegrityError)],
    ids=["unknown phone", "amount of 0"],
)
def test_one_wrong_payment_means_none(load, db, work, wrong, error):
    record_meeting = load("meeting.py").record_meeting
    with pytest.raises(error):
        record_meeting(db, "2027-01-09", [(HALIMA, "contribution", 500), wrong])
    db.commit()
    assert january(work) == [], "half of the meeting was saved"


def test_the_program(run):
    lines = run("meeting.py").ok().lines
    assert lines[:2] == ["Saved: KES 1,050", "Nothing saved: no member has the number 0700000199"]
    assert "Halima Yusuf       KES 2,000" in lines
    assert "Njeri Kamau        KES 1,500" in lines, "Njeri's payment was in the meeting that failed"


def test_kata_not_paid(load, db):
    not_paid = load("kata.py").not_paid
    assert not_paid(db, "2026-11-14") == ["Musa Hassan"]
    assert not_paid(db, "2026-12-12") == ["Kevin Mutua", "Musa Hassan"], "welfare isn't a contribution"
    assert not_paid(db, "2027-01-09") == ["Halima Yusuf", "Kevin Mutua", "Musa Hassan"]
