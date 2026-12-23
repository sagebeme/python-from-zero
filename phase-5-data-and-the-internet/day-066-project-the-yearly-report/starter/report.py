"""Umoja's yearly report: a folder with summary.csv, chart.png and report.xlsx.

    python course.py run 66 report.py 2026
"""

import argparse
import sqlite3
import sys
from contextlib import closing
from pathlib import Path

import matplotlib
import matplotlib.pyplot as plt
import pandas as pd
from make_book import make_book
from matplotlib.figure import Figure
from tables import member_table, month_table, read_members, read_year

matplotlib.use("Agg")


def check_totals(payments: pd.DataFrame, tables: list[pd.DataFrame]) -> int:
    """Return the sum of all the payments, after checking that the column total of every table adds up to it.

    Raises ValueError with both sums when one doesn't.
    """


def draw_months(months: pd.DataFrame, year: int) -> Figure:
    """Return a bar chart of the contributions in each month, with a title that names the year, starting at 0."""


def save_workbook(members: pd.DataFrame, months: pd.DataFrame, path: Path) -> None:
    """Save an Excel file with the sheets Members and Months. Amounts look like 1,500, and the headings stay in view."""


def make_report(db: sqlite3.Connection, year: int, folder: Path) -> int:
    """Write summary.csv (the member table), chart.png and report.xlsx into `folder`, and return the year's total.

    The folder is made if it isn't there. Raises ValueError, before writing anything, when the year has no payments or
    the tables don't add up.
    """


def main() -> None:
    parser = argparse.ArgumentParser(description="Make Umoja's yearly report.")
    parser.add_argument("year", type=int)
    parser.add_argument("--folder", type=Path, help="where to put it (usually report-YEAR)")
    args = parser.parse_args()
    folder = args.folder or Path(f"report-{args.year}")
    with closing(make_book("umoja.db")) as db:
        try:
            total = make_report(db, args.year, folder)
        except ValueError as error:
            sys.exit(f"No report: {error}")
    print(f"KES {total:,} came in during {args.year}. The report is in {folder}")


if __name__ == "__main__":
    main()
