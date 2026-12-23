"""From the database to the two tables of the yearly report."""

import sqlite3

import pandas as pd

KINDS = ["contribution", "welfare", "fine", "joining", "repayment"]  # the report's columns, in this order


def read_members(db: sqlite3.Connection) -> pd.DataFrame:
    """Return a table with the columns id and name of every member, in the order of their ids."""


def read_year(db: sqlite3.Connection, year: int) -> pd.DataFrame:
    """Return the payments of one year, with the columns member_id, month (such as "2026-01"), kind and amount."""


def member_table(payments: pd.DataFrame, members: pd.DataFrame) -> pd.DataFrame:
    """Return a row for every member, in the order of `members`: name, one column for each of KINDS, and total.

    What nobody paid is 0.
    """


def month_table(payments: pd.DataFrame, year: int) -> pd.DataFrame:
    """Return a row for each of the 12 months of `year`: month, one column for each of KINDS, and total.

    A month without payments is there too, with 0 everywhere.
    """
