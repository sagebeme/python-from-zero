"""Turn payments into totals and files."""

import csv


def total_by_member(payments):
    """Return a dictionary: each member's name, and the sum of their payments."""
    totals = {}
    for payment in payments:
        totals[payment["name"]] = totals.get(payment["name"], 0) + payment["amount"]
    return totals


def write_payments(filename, payments):
    """Write a CSV file with the columns when, code, name, phone and amount, the earliest payment first.

    The time looks like 2026-12-12 13:41.
    """
    with open(filename, "w", encoding="utf-8", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["when", "code", "name", "phone", "amount"])
        for payment in sorted(payments, key=lambda payment: payment["when"]):
            when = payment["when"].strftime("%Y-%m-%d %H:%M")
            writer.writerow([when, payment["code"], payment["name"], payment["phone"], payment["amount"]])


def write_rejected(filename, rejected):
    """Write one line for each rejected one, like "Line 5 (not a payment message): Habari Mama".

    The file is written even if nothing was rejected. Then it's empty, and an old one can't confuse anybody.
    """
    with open(filename, "w", encoding="utf-8") as file:
        for item in rejected:
            file.write(f"Line {item['line']} ({item['reason']}): {item['text']}\n")


def summary(payments, rejected, repeats):
    """Return the report for the screen as a list of lines. The lesson shows what they look like."""
    totals = total_by_member(payments)
    lines = [f"{name}: KES {totals[name]:,}" for name in sorted(totals)]
    lines.append(f"Total: KES {sum(totals.values()):,} in {len(payments)} payments")
    lines.append(f"Set aside: {len(rejected)}")
    lines.append(f"Repeated: {repeats}")
    return lines
