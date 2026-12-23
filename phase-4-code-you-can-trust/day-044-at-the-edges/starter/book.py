"""Keeps the savings in a small CSV file. This file is right. You test it."""

import csv
from pathlib import Path


def save_book(path, book):
    """Write `book`, a dictionary of names and shillings, to the CSV file `path`. An old file is replaced."""
    with open(path, "w", encoding="utf-8", newline="") as file:
        writer = csv.writer(file)
        for name, amount in book.items():
            writer.writerow([name, amount])


def load_book(path):
    """Read the file `path` and return the book, with the amounts as whole numbers.

    If there's no such file yet, return an empty dictionary.
    """
    if not Path(path).exists():
        return {}
    book = {}
    with open(path, encoding="utf-8", newline="") as file:
        for name, amount in csv.reader(file):
            book[name] = int(amount)
    return book
