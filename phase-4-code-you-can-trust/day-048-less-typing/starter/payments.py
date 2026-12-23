"""Payments as they come in by M-Pesa, and the members they belong to."""

from dataclasses import dataclass, field, replace


class Payment:
    """One payment. Once it's written down, it can't be changed.

    code    the M-Pesa code, like "TLC4K7QX2M"
    name    who paid
    amount  whole shillings, more than 0. Anything else raises ValueError
    note    what it's for. Empty text if nobody says
    """


class Member:
    """A member, with a list of payments that starts empty."""

    # The fields are: name, phone, payments

    def total(self):
        """Return the sum of all this member's payments, in shillings."""


def without_repeats(payments):
    """Return a new list with each payment once, in the same order. `payments` itself stays as it is.

    Two payments are the same when all their fields are equal.
    """


def corrected(payment, amount):
    """Return a new payment like `payment`, but with another amount. The old one stays as it is."""
