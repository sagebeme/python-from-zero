import re


def hide_codes(text: str) -> str:
    """Return `text` with every M-Pesa code replaced by [code].

    A code is a word of exactly 10 characters, only capital letters and digits, with at least one of each.
    """
