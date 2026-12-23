def seat(names, number):
    """Return the name in seat `number`. The first seat is 1."""
    return names[number - 1]


def at_least(amounts, limit):
    """Return a new list with the amounts that are `limit` or more, in the same order."""
    enough = []
    for amount in amounts:
        if amount >= limit:
            enough.append(amount)
    return enough


def summary(amounts):
    """Return one line: how many paid, how much together, and the most. For an empty list: Nobody has paid yet."""
    if len(amounts) == 0:
        return "Nobody has paid yet."
    return f"{len(amounts)} paid, KES {sum(amounts):,} together, the most was KES {max(amounts):,}"
