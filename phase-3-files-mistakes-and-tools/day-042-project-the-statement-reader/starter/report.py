"""Turn payments into totals and files."""

import csv


def total_by_member(payments):
    """Return a dictionary: each member's name, and the sum of their payments."""


def write_payments(filename, payments):
    """Write a CSV file with the columns when, code, name, phone and amount, the earliest payment first.

    The time looks like 2026-12-12 13:41.
    """


def write_rejected(filename, rejected):
    """Write one line for each rejected one, like "Line 5 (not a payment message): Habari Mama".

    The file is written even if nothing was rejected. Then it's empty, and an old one can't confuse anybody.
    """


def summary(payments, rejected, repeats):
    """Return the report for the screen as a list of lines. The lesson shows what they look like."""
