"""Day 65: The Spreadsheet Everyone Has."""

import pandas as pd
import pytest
from openpyxl import Workbook, load_workbook

ROWS = [("Halima Yusuf", 7100), ("Kevin Mutua", 1500), ("Musa Hassan", 50)]


@pytest.fixture
def sheets(load):
    return load("sheets.py")


@pytest.fixture
def written(sheets, work):
    sheets.write_list(ROWS, work / "test.xlsx")
    assert (work / "test.xlsx").exists(), "write_list didn't save a file"
    book = load_workbook(work / "test.xlsx")
    assert book.sheetnames == ["Payments"], "there should be one sheet, called Payments"
    return book["Payments"]


def by_hand(path, rows):
    """An Excel file as a person makes it."""
    book = Workbook()
    book.active.title = "Notes"
    sheet = book.create_sheet("Payments")
    for row in rows:
        sheet.append(row)
    book.save(path)


def test_write_list_content(written):
    rows = list(written.iter_rows(values_only=True))
    assert rows[0] == ("Name", "Amount")
    assert rows[1:4] == ROWS
    assert rows[4] == ("Total", "=SUM(B2:B4)"), "the total should be a formula over all the amounts"
    assert len(rows) == 5


def test_write_list_looks(written):
    assert written["A1"].font.bold and written["B1"].font.bold, "the headings should be bold"
    assert not written["A2"].font.bold, "only the headings are bold"
    assert [written[f"B{n}"].number_format for n in (2, 4, 5)] == ["#,##0"] * 3, "the total needs the format too"
    assert written.freeze_panes == "A2", "the headings should stay in view"
    assert written.column_dimensions["A"].width == 24


def test_read_list(sheets, work):
    rows = [("Name", "Amount"), (" Halima Yusuf ", 500), (None, None), ("Kevin Mutua", 50), ("Total", "=SUM(B2:B4)")]
    by_hand(work / "njeri.xlsx", rows)
    assert sheets.read_list(work / "njeri.xlsx") == [("Halima Yusuf", 500), ("Kevin Mutua", 50)]


@pytest.mark.parametrize("amount", ["500/-", None, 499.5])
def test_read_list_refuses_odd_amounts(sheets, work, amount):
    by_hand(work / "njeri.xlsx", [("Name", "Amount"), ("Halima Yusuf", 500), ("Kevin Mutua", amount)])
    with pytest.raises(ValueError, match="row 3"):
        sheets.read_list(work / "njeri.xlsx")


def test_write_and_read_again(sheets, work):
    sheets.write_list(ROWS, work / "test.xlsx")
    assert sheets.read_list(work / "test.xlsx") == ROWS


def test_save_tables(sheets, work):
    members = pd.DataFrame({"name": ["Halima Yusuf"], "phone": ["0700000105"]}, index=[7])
    fines = pd.DataFrame({"kind": ["fine", "fine"], "amount": [50, 100]})
    sheets.save_tables({"Members": members, "Fines": fines}, work / "tables.xlsx")
    book = load_workbook(work / "tables.xlsx")
    assert book.sheetnames == ["Members", "Fines"]
    assert list(book["Members"].values) == [("name", "phone"), ("Halima Yusuf", "0700000105")]
    assert list(book["Fines"].values) == [("kind", "amount"), ("fine", 50), ("fine", 100)]


def test_the_program(run, work):
    result = run("sheets.py", timeout=30).ok()
    assert "read back 12 members" in result.out
    assert load_workbook(work / "book.xlsx").sheetnames == ["Members", "Payments"]


def test_kata_column_name(load):
    column_name = load("kata.py").column_name
    assert [column_name(n) for n in (1, 2, 26)] == ["A", "B", "Z"]
    assert [column_name(n) for n in (27, 28, 52, 53)] == ["AA", "AB", "AZ", "BA"]
    assert [column_name(n) for n in (702, 703, 16384)] == ["ZZ", "AAA", "XFD"]
