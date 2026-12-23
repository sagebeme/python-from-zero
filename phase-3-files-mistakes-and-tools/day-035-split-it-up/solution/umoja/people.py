"""Everything about the members."""

PHONES = {"Halima": "0700000105", "Kevin": "0700000104", "Njeri": "0700000103"}


def first_name(full_name):
    """Return the first word of a full name."""
    return full_name.split()[0]


def phone_of(full_name):
    """Return the member's phone number, or None if we don't have it."""
    return PHONES.get(first_name(full_name))
