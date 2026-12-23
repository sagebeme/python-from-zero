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
    try:
        if isinstance(body, str | bytes):
            body = json.loads(body)
        callback = body["Body"]["stkCallback"]  # type: ignore[index]  # when it isn't a dictionary: TypeError, below
        checkout_id = str(callback["CheckoutRequestID"])
        if int(callback["ResultCode"]) != 0:
            return Callback(checkout_id, paid=False)
        items = {item["Name"]: item.get("Value") for item in callback["CallbackMetadata"]["Item"]}
        return Callback(checkout_id, True, items.get("Amount"), items.get("MpesaReceiptNumber"))
    except (KeyError, TypeError, AttributeError) as error:
        raise ValueError("This isn't an M-Pesa callback.") from error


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
    asked = db.execute(
        "SELECT member_id, amount FROM mpesa_requests WHERE checkout_id = ?", (callback.checkout_id,)
    ).fetchone()
    if asked is None:
        return "unknown"
    if not callback.paid:
        status = "failed"
    elif callback.receipt and callback.amount == asked["amount"]:
        status = "paid"
    else:
        status = "check"
    try:
        with db:
            if not set_status(db, callback, status):
                return "repeated"
            if status == "paid":
                db.execute(
                    "INSERT INTO payments (member_id, paid_on, amount, kind, code) VALUES (?, ?, ?, 'contribution', ?)",
                    (asked["member_id"], today.isoformat(), asked["amount"], callback.receipt),
                )
        return status
    except sqlite3.IntegrityError:
        with db:
            return "check" if set_status(db, callback, "check") else "repeated"


def set_status(db: sqlite3.Connection, callback: Callback, status: str) -> bool:
    """Give a waiting request its status and receipt. False when it wasn't waiting any more."""
    done = db.execute(
        "UPDATE mpesa_requests SET status = ?, receipt = ? WHERE checkout_id = ? AND status = 'waiting'",
        (status, callback.receipt, callback.checkout_id),
    )
    return done.rowcount == 1
