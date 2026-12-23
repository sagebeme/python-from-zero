"""The members and their money, and a small login. Ready-made.

This login is only a stand-in, so that you can work on the assistant. The codes are made up and stand in the code,
which a real website must never do. Day 73 and your website from Day 78 show the proper way.
"""

import secrets
from dataclasses import dataclass


@dataclass(frozen=True)
class Member:
    """One member: savings and what's left of a loan, both in whole shillings."""

    phone: str
    name: str
    savings: int
    loan_left: int = 0


MEMBERS = {
    "0700000101": Member("0700000101", "Atieno Odhiambo", 15000),
    "0700000104": Member("0700000104", "Kevin Mutua", 1000),
    "0700000105": Member("0700000105", "Halima Yusuf", 4500),
    "0700000112": Member("0700000112", "Musa Hassan", 8000, loan_left=3300),
}
CODES = {"0700000101": "mango", "0700000104": "baobab", "0700000105": "acacia", "0700000112": "papaya"}


def log_in(phone: str, code: str) -> Member | None:
    """Return the member if the code is right, and None if anything is wrong."""
    right = secrets.compare_digest(CODES.get(phone, "").encode(), code.encode())
    return MEMBERS.get(phone) if right else None
