"""These functions work. What they don't have is type hints. Add them, and change nothing else."""


def fine_total(late, absent):
    """Return the fines for `late` late arrivals (50 each) and `absent` missed meetings (100 each)."""
    return late * 50 + absent * 100


def show(amount):
    """Return an amount the way people read it: KES 1,500."""
    return f"KES {amount:,}"


def find_phone(phones, name):
    """Return the phone number of `name` from the dictionary `phones`, or None if it isn't there."""
    return phones.get(name)


def biggest_first(savings):
    """Return pairs of name and shillings from the dictionary `savings`, with the most savings first."""
    return sorted(savings.items(), key=lambda pair: pair[1], reverse=True)


def print_all(names):
    """Print every name of a list on its own line. It returns nothing."""
    for name in names:
        print(name)
