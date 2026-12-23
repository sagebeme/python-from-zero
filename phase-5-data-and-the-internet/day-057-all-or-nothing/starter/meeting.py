"""Record a whole meeting in Umoja's book: every payment of the day, or none."""

import sqlite3
from contextlib import closing

from make_book import make_book

Payment = tuple[str, str, int]  # phone, kind, amount


def switch_on_rules(db: sqlite3.Connection) -> None:
    """Make this connection refuse payments that point at a member who doesn't exist."""


def savings(db: sqlite3.Connection) -> list[tuple[str, int]]:
    """Return (name, total of their contributions) for every member, by name. A member without any has 0."""


def add_payment(db: sqlite3.Connection, paid_on: str, payment: Payment) -> None:
    """Insert one payment (phone, kind, amount) made on the day `paid_on`. This doesn't commit.

    Raises ValueError when no member has this phone number.
    """


def record_meeting(db: sqlite3.Connection, paid_on: str, payments: list[Payment]) -> int:
    """Save all the payments of one meeting and return their total. If one is wrong, none of them is saved.

    The error (ValueError or sqlite3.IntegrityError) goes on to the caller.
    """


def main() -> None:
    january = [("0700000105", "contribution", 500), ("0700000104", "contribution", 500), ("0700000104", "fine", 50)]
    typing_mistake = [("0700000103", "contribution", 500), ("0700000199", "contribution", 500)]
    with closing(make_book()) as db:
        switch_on_rules(db)
        for payments in [january, typing_mistake]:
            try:
                print(f"Saved: KES {record_meeting(db, '2027-01-09', payments):,}")
            except (ValueError, sqlite3.IntegrityError) as error:
                print(f"Nothing saved: {error}")
        for name, total in savings(db):
            print(f"{name:<18} KES {total:>5,}")


if __name__ == "__main__":
    main()
