import sqlite3
from contextlib import closing
from datetime import date
from pathlib import Path


def back_up(database: Path, folder: Path, today: date) -> Path:
    """Copy a database into `folder` as umoja-2026-12-24.db (with the date of `today`), and return the copy's path.

    The copy is good even when the website is running. The folder is made when it isn't there yet.
    """
