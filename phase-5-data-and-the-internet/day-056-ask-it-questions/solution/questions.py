"""Questions about Umoja's money, asked in SQL."""

import sqlite3
from contextlib import closing

from make_book import make_book


def payments_of(db: sqlite3.Connection, member_id: int) -> list[tuple[str, str, int]]:
    """Return one member's payments as (paid_on, kind, amount), oldest first, and by kind within a day."""
    return db.execute(
        "SELECT paid_on, kind, amount FROM payments WHERE member_id = ? ORDER BY paid_on, kind",
        (member_id,),
    ).fetchall()


def biggest(db: sqlite3.Connection, kind: str, limit: int) -> list[tuple[int, int]]:
    """Return the `limit` biggest payments of one kind as (member_id, amount).

    The biggest comes first. When two are equal, the lower member_id comes first.
    """
    return db.execute(
        "SELECT member_id, amount FROM payments WHERE kind = ? ORDER BY amount DESC, member_id LIMIT ?",
        (kind, limit),
    ).fetchall()


def total_by_kind(db: sqlite3.Connection, start: str, end: str) -> dict[str, int]:
    """Return the total of each kind of payment from `start` to `end`, both days included. Dates are YYYY-MM-DD."""
    rows = db.execute(
        "SELECT kind, sum(amount) FROM payments WHERE paid_on BETWEEN ? AND ? GROUP BY kind",
        (start, end),
    )
    return {kind: total for kind, total in rows}


def main() -> None:
    with closing(make_book()) as db:
        print("Halima's payments")
        for paid_on, kind, amount in payments_of(db, 5):
            print(f"  {paid_on}  {kind:<13} KES {amount:>6,}")
        print("October to December")
        for kind, total in total_by_kind(db, "2026-10-01", "2026-12-31").items():
            print(f"  {kind:<13} KES {total:>6,}")


if __name__ == "__main__":
    main()
