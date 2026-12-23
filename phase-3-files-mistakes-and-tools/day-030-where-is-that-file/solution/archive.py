from pathlib import Path


def minutes_path(base, year, month):
    """Return the path of one month's minutes under the folder `base`: base/2026/2026-03.txt for March 2026.

    This only makes the path. It doesn't make the file.
    """
    return Path(base) / str(year) / f"{year}-{month:02}.txt"


def save_minutes(base, year, month, text):
    """Write `text` to that month's file, making the folders if they aren't there yet. Return the path."""
    path = minutes_path(base, year, month)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")
    return path


def text_files(base):
    """Return the names (without folders) of all .txt files in `base` and in every folder inside it, sorted."""
    return sorted([path.name for path in Path(base).rglob("*.txt")])
