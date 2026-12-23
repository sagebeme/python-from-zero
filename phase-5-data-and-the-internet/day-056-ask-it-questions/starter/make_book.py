"""Ready to use: builds Umoja's database from members.csv and payments.csv. You don't change this file."""

import csv
import sqlite3
from pathlib import Path


def read(path: str) -> list[dict[str, str]]:
    """Return the rows of a CSV file as dictionaries."""
    with open(path, encoding="utf-8", newline="") as file:
        return list(csv.DictReader(file))


def make_book(path: str = ":memory:") -> sqlite3.Connection:
    """Return an open database with the members and payments in it. A file that's already filled stays as it is."""
    db = sqlite3.connect(path)
    db.executescript(Path("schema.sql").read_text(encoding="utf-8"))
    if db.execute("SELECT count(*) FROM members").fetchone() == (0,):
        members = [(row["name"], row["phone"]) for row in read("members.csv")]
        db.executemany("INSERT INTO members (name, phone) VALUES (?, ?)", members)
        ids = {phone: number for number, phone in db.execute("SELECT id, phone FROM members")}
        payments = [
            (ids[row["phone"]], row["paid_on"], int(row["amount"]), row["kind"], row["code"] or None)
            for row in read("payments.csv")
        ]
        db.executemany("INSERT INTO payments (member_id, paid_on, amount, kind, code) VALUES (?, ?, ?, ?, ?)", payments)
        db.commit()
    return db
