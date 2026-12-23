import json
from pathlib import Path


def load_book(filename):
    """Return the book saved in the file, or an empty dictionary if there's no such file yet."""


def save_book(filename, book):
    """Save the book as JSON, safely.

    It's written to a second file first, which then takes the place of the old one. If something
    goes wrong while writing, the old file is still whole.
    """
    # The second file's name: the first one's, with .tmp at the end.


def record_payment(filename, name, amount):
    """Load the book, add `amount` to the member's savings, save it, and return the new savings."""
