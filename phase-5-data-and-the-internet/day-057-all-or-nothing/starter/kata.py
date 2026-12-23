import sqlite3


def not_paid(db: sqlite3.Connection, paid_on: str) -> list[str]:
    """Return the names of the members with no contribution on the day `paid_on`, by name."""
