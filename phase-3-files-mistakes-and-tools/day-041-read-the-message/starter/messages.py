import re
from datetime import datetime


def read_message(text):
    """Return the parts of an M-Pesa message about money received, or None if the text isn't one.

    A dictionary with code, amount (an int), name ("Halima Yusuf"), phone, and when (a datetime).
    An amount with cents, like Ksh500.50, isn't accepted: we count in whole shillings.
    Raises ValueError if the message has the right shape, but an impossible date such as 31/02/27.
    """


def find_codes(text):
    """Return a list of all M-Pesa codes in the text: words of 10 capitals and digits that start with a capital."""


def hide_phones(text):
    """Return the text with the middle of every phone number hidden: 0700000105 becomes 0700***105."""
