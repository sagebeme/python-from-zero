from pathlib import Path


def minutes_path(base, year, month):
    """Return the path of one month's minutes under the folder `base`: base/2026/2026-03.txt for March 2026.

    This only makes the path. It doesn't make the file.
    """
    # f"{3:02}" gives "03": at least two digits, filled up with a zero.


def save_minutes(base, year, month, text):
    """Write `text` to that month's file, making the folders if they aren't there yet. Return the path."""


def text_files(base):
    """Return the names (without folders) of all .txt files in `base` and in every folder inside it, sorted."""
