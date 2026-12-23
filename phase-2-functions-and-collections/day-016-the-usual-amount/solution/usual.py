# In all three, the def line needs a change too: add the default values.


def contribution(name, amount=500):
    """Return a line like "Halima paid KES 500". The amount is usually 500."""
    return f"{name} paid KES {amount:,}"


def fine_for(late=False, absent=False):
    """Return the fine: 100 if absent, 50 if late, otherwise 0. Both are usually False."""
    if absent:
        return 100
    if late:
        return 50
    return 0


def each_month(amount, months=3, percent=10):
    """Return what to pay each month for a loan with interest, rounded up. Usually 3 months and 10 percent."""
    total = amount + amount * percent // 100
    payment = total // months
    if total % months > 0:
        payment = payment + 1
    return payment
