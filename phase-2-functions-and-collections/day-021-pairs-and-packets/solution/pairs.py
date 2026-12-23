def loan_cost(amount):
    """Return two things: the interest (10 percent, whole shillings) and the total to pay back."""
    interest = amount * 10 // 100
    return interest, amount + interest


def share(amount, people):
    """Return two things: what each person gets in whole shillings, and what's left over."""
    return amount // people, amount % people


def total_paid(payments, name):
    """Return how much `name` has paid in all. `payments` is a list of (name, amount) tuples."""
    total = 0
    for payer, amount in payments:
        if payer == name:
            total = total + amount
    return total


def pair_up(names, amounts):
    """Return a list of (name, amount) tuples. Stops with a ValueError if the lists aren't equally long."""
    return list(zip(names, amounts, strict=True))
