"""From the database to the two tables of the yearly report."""

import sqlite3

import pandas as pd

KINDS = ["contribution", "welfare", "fine", "joining", "repayment"]  # the report's columns, in this order


def read_members(db: sqlite3.Connection) -> pd.DataFrame:
    """Return a table with the columns id and name of every member, in the order of their ids."""
    return pd.read_sql_query("SELECT id, name FROM members ORDER BY id", db)


def read_year(db: sqlite3.Connection, year: int) -> pd.DataFrame:
    """Return the payments of one year, with the columns member_id, month (such as "2026-01"), kind and amount."""
    question = """
        SELECT member_id, substr(paid_on, 1, 7) AS month, kind, amount
        FROM payments WHERE paid_on BETWEEN ? AND ? ORDER BY id
    """
    return pd.read_sql_query(question, db, params=(f"{year}-01-01", f"{year}-12-31"))


def member_table(payments: pd.DataFrame, members: pd.DataFrame) -> pd.DataFrame:
    """Return a row for every member, in the order of `members`: name, one column for each of KINDS, and total.

    What nobody paid is 0.
    """
    table = payments.pivot_table(index="member_id", columns="kind", values="amount", aggfunc="sum", fill_value=0)
    table = table.reindex(index=members["id"], columns=KINDS, fill_value=0)
    table["total"] = table.sum(axis="columns")
    table.insert(0, "name", members["name"].tolist())
    return table.reset_index(drop=True)


def month_table(payments: pd.DataFrame, year: int) -> pd.DataFrame:
    """Return a row for each of the 12 months of `year`: month, one column for each of KINDS, and total.

    A month without payments is there too, with 0 everywhere.
    """
    months = [f"{year}-{number:02d}" for number in range(1, 13)]
    table = payments.pivot_table(index="month", columns="kind", values="amount", aggfunc="sum", fill_value=0)
    table = table.reindex(index=months, columns=KINDS, fill_value=0)
    table["total"] = table.sum(axis="columns")
    table.insert(0, "month", months)
    return table.reset_index(drop=True)
