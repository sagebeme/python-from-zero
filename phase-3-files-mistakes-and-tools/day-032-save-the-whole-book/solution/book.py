import json
from pathlib import Path


def load_book(filename):
    """Return the book saved in the file, or an empty dictionary if there's no such file yet."""
    path = Path(filename)
    if not path.exists():
        return {}
    with open(path, encoding="utf-8") as file:
        return json.load(file)


def save_book(filename, book):
    """Save the book as JSON, safely.

    It's written to a second file first, which then takes the place of the old one. If something
    goes wrong while writing, the old file is still whole.
    """
    path = Path(filename)
    temporary = path.with_name(path.name + ".tmp")
    with open(temporary, "w", encoding="utf-8") as file:
        json.dump(book, file, indent=2, ensure_ascii=False)
    temporary.replace(path)


def record_payment(filename, name, amount):
    """Load the book, add `amount` to the member's savings, save it, and return the new savings."""
    book = load_book(filename)
    book[name]["savings"] = book[name]["savings"] + amount
    save_book(filename, book)
    return book[name]["savings"]
