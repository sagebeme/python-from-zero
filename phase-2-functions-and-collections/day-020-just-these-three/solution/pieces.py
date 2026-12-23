def last_ones(amounts, count):
    """Return the last `count` amounts, in the same order, or all of them if there are fewer."""
    if count == 0:
        return []
    return amounts[-count:]


def numbered(names):
    """Return a list of texts with a number in front of each name, starting at 1: "1. Atieno"."""
    lines = []
    for number, name in enumerate(names, start=1):
        lines.append(f"{number}. {name}")
    return lines


def add_guest(name, guests=None):
    """Put `name` at the end of `guests` and return `guests`. Without `guests`, start with an empty list."""
    if guests is None:
        guests = []
    guests.append(name)
    return guests
