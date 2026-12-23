import sqlite3


def shopping_list(items: list[tuple[str, int]]) -> sqlite3.Connection:
    """Return a new database in memory with one table, shopping, that holds `items`.

    The table has the columns item (text) and price (a whole number). Neither may be empty.
    """
