"""Umoja's database: the connection, and every question we ask it."""

import sqlite3
from collections.abc import Iterator
from contextlib import closing
from pathlib import Path

DATABASE = "umoja.db"  # app.py puts the path from the settings here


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


def find_member(db: sqlite3.Connection, member_id: int) -> sqlite3.Row | None:
    """The member with this id (id, name, phone, role), or None. The role is None when they can't log in."""
    return db.execute(
        "SELECT id, name, phone, role FROM members LEFT JOIN logins ON logins.member_id = members.id WHERE id = ?",
        (member_id,),
    ).fetchone()


def find_login(db: sqlite3.Connection, phone: str) -> sqlite3.Row | None:
    """The member_id and password_hash for a phone number, or None when it can't log in."""
    return db.execute(
        "SELECT member_id, password_hash FROM logins JOIN members ON members.id = logins.member_id WHERE phone = ?",
        (phone,),
    ).fetchone()


def all_members(db: sqlite3.Connection) -> list[sqlite3.Row]:
    """Every member with id, name and savings, in the order of their ids."""
    return db.execute(
        """
        SELECT members.id, members.name, COALESCE(SUM(payments.amount), 0) AS savings
        FROM members LEFT JOIN payments ON payments.member_id = members.id AND payments.kind = 'contribution'
        GROUP BY members.id ORDER BY members.id
        """
    ).fetchall()


def payments_of(db: sqlite3.Connection, member_id: int) -> list[sqlite3.Row]:
    """A member's payments (paid_on, amount, kind, code), the newest first."""
    return db.execute(
        "SELECT paid_on, amount, kind, code FROM payments WHERE member_id = ? ORDER BY paid_on DESC, id DESC",
        (member_id,),
    ).fetchall()


def savings_of(db: sqlite3.Connection, member_id: int) -> int:
    """A member's savings: their contributions added up."""
    row = db.execute(
        "SELECT COALESCE(SUM(amount), 0) FROM payments WHERE member_id = ? AND kind = 'contribution'", (member_id,)
    ).fetchone()
    return row[0]


def add_payment(
    db: sqlite3.Connection, member_id: int, paid_on: str, amount: int, kind: str, code: str | None
) -> None:
    """Record a payment. Raises sqlite3.IntegrityError when the code is in the book already."""
    with db:
        db.execute(
            "INSERT INTO payments (member_id, paid_on, amount, kind, code) VALUES (?, ?, ?, ?, ?)",
            (member_id, paid_on, amount, kind, code),
        )


def requests_of(db: sqlite3.Connection, member_id: int) -> list[sqlite3.Row]:
    """A member's M-Pesa requests that aren't in the book (amount, status), the newest first, ten at most."""
    return db.execute(
        """
        SELECT amount, status FROM mpesa_requests WHERE member_id = ? AND status != 'paid'
        ORDER BY rowid DESC LIMIT 10
        """,
        (member_id,),
    ).fetchall()


def requests_to_check(db: sqlite3.Connection) -> list[sqlite3.Row]:
    """The M-Pesa requests a person must look at: name, amount we asked for, and receipt."""
    return db.execute(
        """
        SELECT name, amount, receipt FROM mpesa_requests JOIN members ON members.id = member_id
        WHERE status = 'check' ORDER BY mpesa_requests.rowid
        """
    ).fetchall()


def wrong_logins(db: sqlite3.Connection, phone: str, since: float) -> int:
    """How many wrong tries this phone number had after `since`."""
    return db.execute("SELECT COUNT(*) FROM wrong_logins WHERE phone = ? AND at > ?", (phone, since)).fetchone()[0]


def add_wrong_login(db: sqlite3.Connection, phone: str, now: float) -> None:
    """Remember a wrong try, and forget those of more than a day ago."""
    with db:
        db.execute("DELETE FROM wrong_logins WHERE at < ?", (now - 24 * 60 * 60,))
        db.execute("INSERT INTO wrong_logins (phone, at) VALUES (?, ?)", (phone, now))


def set_login(db: sqlite3.Connection, phone: str, password_hash: str, role: str) -> bool:
    """Let the member with this phone number log in as `role`, "member" or "treasurer". False when there's no such one.

    A member who could log in already gets the new password and the new role.
    """
    with db:
        done = db.execute(
            """
            INSERT INTO logins (member_id, password_hash, role) SELECT id, ?, ? FROM members WHERE phone = ?
            ON CONFLICT (member_id) DO UPDATE SET password_hash = excluded.password_hash, role = excluded.role
            """,
            (password_hash, role, phone),
        )
    return done.rowcount == 1
