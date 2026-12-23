import csv


def read_payments(filename):
    """Return the file's rows as a list of dictionaries. The amount in each one is an int."""
    payments = []
    with open(filename, encoding="utf-8", newline="") as file:
        for row in csv.DictReader(file):
            row["amount"] = int(row["amount"])
            payments.append(row)
    return payments


def total_by_member(payments):
    """Return a dictionary: each member's name, and the sum of their payments."""
    totals = {}
    for payment in payments:
        name = payment["member"]
        totals[name] = totals.get(name, 0) + payment["amount"]
    return totals


def write_totals(filename, totals):
    """Write a CSV file with the columns member and total, sorted by the member's name."""
    with open(filename, "w", encoding="utf-8", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["member", "total"])
        for name in sorted(totals):
            writer.writerow([name, totals[name]])
