"""Umoja's database: the connection, and every question we ask it."""

import sqlite3
from collections.abc import Iterator
from contextlib import closing
from pathlib import Path

DATABASE = "umoja.db"


def connect(path: str) -> sqlite3.Connection:
    """Open the database at `path`. Its rows can be read by column name: row["name"]."""
    # FastAPI may open the connection in one thread and use it in another, never in two at once. So this is safe.
    db = sqlite3.connect(path, check_same_thread=False)
    db.row_factory = sqlite3.Row
    db.execute("PRAGMA foreign_keys = ON")
    return db


def create_if_missing(path: str) -> None:
    """Make the database at `path` from schema.sql and sample.sql. If the file is there already, do nothing."""
    if Path(path).exists():
        return
    with closing(connect(path)) as db:
        for script in ("schema.sql", "sample.sql"):
            db.executescript(Path(script).read_text(encoding="utf-8"))


def get_db() -> Iterator[sqlite3.Connection]:
    """Lend one request its own connection to DATABASE, and close it afterwards, even after an error."""
    db = connect(DATABASE)
    try:
        yield db
    finally:
        db.close()


def all_members(db: sqlite3.Connection) -> list[sqlite3.Row]:
    """Every member with id, name and savings, in the order of their ids.

    Savings are the contributions added up: fines and other kinds don't count. Without any, savings are 0.
    """
    return db.execute(
        """
        SELECT members.id, members.name, COALESCE(SUM(payments.amount), 0) AS savings
        FROM members LEFT JOIN payments ON payments.member_id = members.id AND payments.kind = 'contribution'
        GROUP BY members.id ORDER BY members.id
        """
    ).fetchall()


def find_member(db: sqlite3.Connection, member_id: int) -> sqlite3.Row | None:
    """The member with this id (id, name, phone), or None."""
    return db.execute("SELECT id, name, phone FROM members WHERE id = ?", (member_id,)).fetchone()


def payments_of(db: sqlite3.Connection, member_id: int) -> list[sqlite3.Row]:
    """A member's payments (paid_on, amount, kind, code), the newest first."""
    return db.execute(
        "SELECT paid_on, amount, kind, code FROM payments WHERE member_id = ? ORDER BY paid_on DESC, id DESC",
        (member_id,),
    ).fetchall()


def add_member(db: sqlite3.Connection, name: str, phone: str) -> None:
    """Save a new member for good. Raises sqlite3.IntegrityError when we have this phone number already."""
    with db:
        db.execute("INSERT INTO members (name, phone) VALUES (?, ?)", (name, phone))
