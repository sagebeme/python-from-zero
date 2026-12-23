def next_receipt(last):
    """Return the receipt number after `last` as text with at least four digits, like "UM-0008"."""
    digits = f"{last + 1}"
    while len(digits) < 4:
        digits = "0" + digits
    return f"UM-{digits}"


print(next_receipt(7))
print(next_receipt(7))
