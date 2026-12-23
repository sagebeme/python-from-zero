"""Payments as they come in by M-Pesa, and the members they belong to."""

from dataclasses import dataclass, field, replace


@dataclass(frozen=True)
class Payment:
    """One payment. Once it's written down, it can't be changed.

    code    the M-Pesa code, like "TLC4K7QX2M"
    name    who paid
    amount  whole shillings, more than 0. Anything else raises ValueError
    note    what it's for. Empty text if nobody says
    """

    code: str
    name: str
    amount: int
    note: str = ""

    def __post_init__(self):
        if self.amount <= 0:
            raise ValueError(f"a payment must be more than 0 shillings, not {self.amount}")


@dataclass
class Member:
    """A member, with a list of payments that starts empty."""

    name: str
    phone: str
    payments: list = field(default_factory=list)

    def total(self):
        """Return the sum of all this member's payments, in shillings."""
        return sum(payment.amount for payment in self.payments)


def without_repeats(payments):
    """Return a new list with each payment once, in the same order. `payments` itself stays as it is.

    Two payments are the same when all their fields are equal.
    """
    once = []
    for payment in payments:
        if payment not in once:
            once.append(payment)
    return once


def corrected(payment, amount):
    """Return a new payment like `payment`, but with another amount. The old one stays as it is."""
    return replace(payment, amount=amount)
