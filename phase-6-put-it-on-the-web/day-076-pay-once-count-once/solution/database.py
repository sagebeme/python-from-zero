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


def find_member(db: sqlite3.Connection, member_id: int) -> sqlite3.Row | None:
    """The member with this id (id, name, phone), or None."""
    return db.execute("SELECT id, name, phone FROM members WHERE id = ?", (member_id,)).fetchone()


def member_names(db: sqlite3.Connection) -> list[sqlite3.Row]:
    """The id and name of every member."""
    return db.execute("SELECT id, name FROM members ORDER BY id").fetchall()


def last_requests(db: sqlite3.Connection) -> list[sqlite3.Row]:
    """The last ten payments we asked M-Pesa for (name, amount, status), the newest first."""
    return db.execute(
        """
        SELECT name, amount, status FROM mpesa_requests JOIN members ON members.id = member_id
        ORDER BY mpesa_requests.rowid DESC LIMIT 10
        """
    ).fetchall()
