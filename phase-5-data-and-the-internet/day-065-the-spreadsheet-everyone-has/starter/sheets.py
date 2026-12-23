"""Make Excel files that people can work with, and read theirs."""

from pathlib import Path

import pandas as pd
from openpyxl import Workbook, load_workbook
from openpyxl.styles import Font

Row = tuple[str, int]  # a member's name and an amount


def write_list(rows: list[Row], path: Path) -> None:
    """Save the names and amounts as an Excel file with one sheet, called Payments.

    Row 1 holds the headings Name and Amount, in bold, and stays in view when you scroll. Column A is 24 wide, and the
    amounts look like 1,500. The last row holds the word Total and a formula that adds up the amounts.
    """


def read_list(path: Path) -> list[Row]:
    """Return the names and amounts from the sheet Payments of an Excel file made by a person or by write_list.

    The headings, the row Total and rows without a name are left out. Spaces around a name are cut off. Raises
    ValueError, with the row's number, when an amount isn't a whole number.
    """


def save_tables(tables: dict[str, pd.DataFrame], path: Path) -> None:
    """Save several pandas tables in one Excel file: a sheet for each, named by its key, without the index."""


def main() -> None:
    members = pd.read_csv("members.csv", dtype={"phone": "str"})
    payments = pd.read_csv("payments.csv", dtype={"phone": "str"})
    totals = payments.groupby("phone", as_index=False)["amount"].sum()
    names = members.merge(totals, on="phone", how="left")
    rows = [(name, int(amount)) for name, amount in zip(names["name"], names["amount"], strict=True)]
    write_list(rows, Path("members.xlsx"))
    print(f"Saved members.xlsx, and read back {len(read_list(Path('members.xlsx')))} members")
    save_tables({"Members": members, "Payments": payments}, Path("book.xlsx"))
    print("Saved book.xlsx with the sheets Members and Payments")


if __name__ == "__main__":
    main()
