"""Njeri's search: type a name, see that member's phone number. It gives away far too much. Mend find_phone."""

import sqlite3
from contextlib import closing

from make_book import make_book


def find_phone(db: sqlite3.Connection, name: str) -> list[tuple[str, str]]:
    """Return (name, phone) of the members with exactly this name. Nobody found: an empty list."""
    return db.execute("SELECT name, phone FROM members WHERE name = ?", (name,)).fetchall()


def main() -> None:
    with closing(make_book()) as db:
        for name in ["Halima Yusuf", "Mary Ng'ang'a", "x' OR '1'='1"]:
            print(f"Searching for: {name}")
            try:
                print(f"  {find_phone(db, name)}")
            except sqlite3.OperationalError as error:
                print(f"  It broke: {error}")


if __name__ == "__main__":
    main()
