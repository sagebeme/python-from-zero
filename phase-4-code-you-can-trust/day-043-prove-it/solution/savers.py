"""This file is right. The tests in kata.py are the problem."""


def biggest_saver(book):
    """Return the name with the most savings in `book`, a dictionary of names and shillings.

    If two have the same, the one that comes first in the book wins. An empty book gives None.
    """
    best = None
    for name, amount in book.items():
        if best is None or amount > book[best]:
            best = name
    return best
