import re


def is_phone(text):
    """Return True if the whole text is a phone number: 10 digits that start with 07 or 01. Otherwise False."""
    return re.fullmatch(r"0[17]\d{8}", text) is not None
