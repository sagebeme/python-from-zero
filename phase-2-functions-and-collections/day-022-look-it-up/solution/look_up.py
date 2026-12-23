def phone_of(phones, name):
    """Return the phone number of `name`, or the text "not in the book"."""
    return phones.get(name, "not in the book")


def report(savings):
    """Return a list of texts, one for each entry in `savings`: "Halima: KES 4,500"."""
    lines = []
    for name, amount in savings.items():
        lines.append(f"{name}: KES {amount:,}")
    return lines


def count_late(names):
    """Return a dictionary: each name, and how often it's in the list."""
    counts = {}
    for name in names:
        counts[name] = counts.get(name, 0) + 1
    return counts


def pay(savings, name, amount):
    """Add `amount` to what `name` has. A new name starts at 0. This changes `savings`, and returns nothing."""
    savings[name] = savings.get(name, 0) + amount
