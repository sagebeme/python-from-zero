last = 7


def next_receipt():
    """Return the next receipt number as text, like "UM-0008"."""
    global last
    last = last + 1
    return f"UM-{last}"


# The same call three times, and three different answers.
print(next_receipt())
print(next_receipt())
print(next_receipt())
