from collections import Counter, defaultdict
from itertools import accumulate
from statistics import mean, median


def most_often_late(names, how_many):
    """Return the names that come up most, as pairs (name, times), the most frequent first."""
    return Counter(names).most_common(how_many)


def group_payments(payments):
    """Return a dictionary: each name, with a list of all their amounts. `payments` is a list of (name, amount)."""
    groups = defaultdict(list)
    for name, amount in payments:
        groups[name].append(amount)
    return dict(groups)


def box_over_time(amounts):
    """Return a list with what was in the box after each payment: [500, 700, 500] gives [500, 1200, 1700]."""
    return list(accumulate(amounts))


def usual_payment(amounts):
    """Return two numbers: the mean, rounded to a whole shilling, and the median."""
    return round(mean(amounts)), median(amounts)
