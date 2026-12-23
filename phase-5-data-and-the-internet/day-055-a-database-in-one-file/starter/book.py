"""Umoja's book as a database: one file, umoja.db, that keeps its own rules."""

import csv
import sqlite3
from contextlib import closing
from pathlib import Path


def make_tables(db: sqlite3.Connection) -> None:
    """Make the tables that schema.sql describes. Tables that are already there stay as they are."""


def add_member(db: sqlite3.Connection, name: str, phone: str) -> int:
    """Save one new member for good, and return the id the database gave them.

    Raises sqlite3.IntegrityError when somebody already has this phone number.
    """


def all_members(db: sqlite3.Connection) -> list[tuple[int, str, str]]:
    """Return every member as a tuple (id, name, phone), in the order of their ids."""


def import_members(db: sqlite3.Connection, path: str) -> int:
    """Add every member in the CSV file `path` (columns name and phone). Return how many were added."""


def main() -> None:
    with closing(sqlite3.connect("umoja.db")) as db:
        make_tables(db)
        if not all_members(db):
            print(f"New book. Members added: {import_members(db, 'members.csv')}")
        for number, name, phone in all_members(db):
            print(f"{number:>3}  {name:<20} {phone}")


if __name__ == "__main__":
    main()
