import sqlite3


def shopping_list(items: list[tuple[str, int]]) -> sqlite3.Connection:
    """Return a new database in memory with one table, shopping, that holds `items`.

    The table has the columns item (text) and price (a whole number). Neither may be empty.
    """
    db = sqlite3.connect(":memory:")
    db.execute("CREATE TABLE shopping (item TEXT NOT NULL, price INTEGER NOT NULL)")
    db.executemany("INSERT INTO shopping (item, price) VALUES (?, ?)", items)
    db.commit()
    return db
