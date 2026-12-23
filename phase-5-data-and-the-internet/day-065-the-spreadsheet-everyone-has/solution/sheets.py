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
    book = Workbook()
    sheet = book.active
    sheet.title = "Payments"
    sheet.append(["Name", "Amount"])
    for row in rows:
        sheet.append(row)
    sheet.append(["Total", f"=SUM(B2:B{len(rows) + 1})"])
    for cell in sheet[1]:
        cell.font = Font(bold=True)
    for (cell,) in sheet.iter_rows(min_row=2, min_col=2, max_col=2):
        cell.number_format = "#,##0"
    sheet.column_dimensions["A"].width = 24
    sheet.freeze_panes = "A2"
    book.save(path)


def read_list(path: Path) -> list[Row]:
    """Return the names and amounts from the sheet Payments of an Excel file made by a person or by write_list.

    The headings, the row Total and rows without a name are left out. Spaces around a name are cut off. Raises
    ValueError, with the row's number, when an amount isn't a whole number.
    """
    sheet = load_workbook(path)["Payments"]
    found = []
    for number, (name, amount) in enumerate(sheet.iter_rows(min_row=2, max_col=2, values_only=True), start=2):
        name = str(name or "").strip()
        if name in ("", "Total"):
            continue
        if not isinstance(amount, int):
            raise ValueError(f"row {number}: {amount!r} isn't a whole number")
        found.append((name, amount))
    return found


def save_tables(tables: dict[str, pd.DataFrame], path: Path) -> None:
    """Save several pandas tables in one Excel file: a sheet for each, named by its key, without the index."""
    with pd.ExcelWriter(path) as writer:
        for name, table in tables.items():
            table.to_excel(writer, sheet_name=name, index=False)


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
