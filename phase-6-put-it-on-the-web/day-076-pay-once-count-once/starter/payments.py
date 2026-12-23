"""What we do when M-Pesa says something. Three things must never happen:

1. A payment is counted twice.
2. A payment is counted with another amount than the one we asked for.
3. A payment that failed is counted.
"""

import json
import sqlite3
from dataclasses import dataclass
from datetime import date


@dataclass(frozen=True)
class Callback:
    """The parts of a callback we need. `amount` and `receipt` are None when nothing was paid."""

    checkout_id: str
    paid: bool
    amount: float | None = None
    receipt: str | None = None


def read_callback(body: object) -> Callback:
    """Take what we need out of the body of a callback. Raises ValueError when it isn't one.

    `body` is a dictionary, or the same thing still as JSON text or bytes.
    """
    # Everything is in body["Body"]["stkCallback"]. Paid means: int(ResultCode) is 0.
    # Only a paid one has ["CallbackMetadata"]["Item"], a list of {"Name": ..., "Value": ...} in any order.
    # An item can have no "Value". A key that's missing gives a KeyError: turn it into a ValueError.


def save_request(db: sqlite3.Connection, checkout_id: str, member_id: int, amount: int) -> None:
    """Remember what we asked for, before the callback comes."""
    with db:
        db.execute(
            "INSERT INTO mpesa_requests (checkout_id, member_id, amount) VALUES (?, ?, ?)",
            (checkout_id, member_id, amount),
        )


def record_callback(db: sqlite3.Connection, callback: Callback, today: date) -> str:
    """Do what a callback asks, at most once. Returns what happened:

    "unknown"    we never asked for this payment: nothing changes
    "repeated"   this request has had its answer already: nothing changes
    "failed"     nothing was paid: the request is marked failed
    "paid"       the money is in payments as a contribution, with the receipt as its code, and the request is paid
    "check"      paid, but with another amount, without a receipt, or with a receipt that's in the book already:
                 the request is marked check, and nothing goes in payments
    """
    # 1. Find the request with callback.checkout_id.
    # 2. Decide the new status: "paid", "check" or "failed".
    # 3. In one transaction (with db:), UPDATE the request ... WHERE checkout_id = ? AND status = 'waiting'.
    #    If its rowcount is 0, somebody was here before: "repeated". If the status is "paid", INSERT the payment.
    # 4. payments.code is UNIQUE. An sqlite3.IntegrityError undoes the whole transaction: then set "check".
