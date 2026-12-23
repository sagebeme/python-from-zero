"""Rule 5: a member may borrow up to three times their own savings. This file is right. You test it."""


def may_borrow(amount, savings):
    """Return True if a member with `savings` shillings may borrow `amount` shillings, and False if it's too much.

    Raises ValueError if `amount` is 0 or less: that isn't a loan.
    """
    if amount <= 0:
        raise ValueError(f"a loan must be more than 0 shillings, not {amount}")
    return amount <= 3 * savings
