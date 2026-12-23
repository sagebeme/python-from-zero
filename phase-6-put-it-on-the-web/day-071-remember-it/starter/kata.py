import sqlite3


def who_missed(db: sqlite3.Connection, meeting: str) -> list[str]:
    """The names of the members with no contribution on the day `meeting` ("2026-11-14"), from A to Z."""
