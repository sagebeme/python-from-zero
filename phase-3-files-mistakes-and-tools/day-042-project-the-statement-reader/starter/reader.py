"""Turn M-Pesa messages into payments."""

import re
from datetime import datetime


class BadMessage(Exception):
    """This text can't be used as a payment. The message says why."""


def read_message(text):
    """Return a payment: a dictionary with code, amount (an int), name, phone and when (a datetime).

    Raises BadMessage("not a payment message") if the text has another shape, and BadMessage("impossible date")
    if there's no such day or time.
    """
    # Your read_message from Day 41 does nearly all of this. Copy it, and raise instead of returning None.


def read_messages(lines):
    """Read many lines, and return three things: the payments, the rejected lines, and how many were repeats.

    Empty lines are skipped. Each rejected line is a dictionary with line (its number, from 1), reason and text.
    The same payment a second time is a repeat: it's counted, and otherwise ignored. A code that was used before with
    other details is rejected, with the reason "code used before with other details".
    """
