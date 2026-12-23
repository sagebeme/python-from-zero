def interest(amount):
    """Return the interest on a loan: 10 percent of the amount, in whole shillings."""
    return amount * 10 // 100


def to_repay(amount):
    """Return what must be paid back: the loan and its interest."""
    return amount + interest(amount)


def can_borrow(savings, amount):
    """Return True if the amount is at most three times the savings, otherwise False."""
    return amount <= savings * 3


# Try your functions down here. They return, so put print( ) around the call.
print(to_repay(9000))
