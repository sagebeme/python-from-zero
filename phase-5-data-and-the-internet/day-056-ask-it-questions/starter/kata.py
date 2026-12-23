import sqlite3


def often_fined(db: sqlite3.Connection, times: int) -> list[tuple[int, int]]:
    """Return (member_id, number of fines) of everybody fined at least `times` times.

    The most fined comes first. When two are equal, the lower member_id comes first.
    """
