import csv


def to_commas(source, target):
    """Read the file `source`, which has ; between its values, and write the same rows to `target` with commas."""
    with open(source, encoding="utf-8", newline="") as file:
        rows = list(csv.reader(file, delimiter=";"))
    with open(target, "w", encoding="utf-8", newline="") as file:
        csv.writer(file).writerows(rows)
