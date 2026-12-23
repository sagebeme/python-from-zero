"""Day 66: Project: The Yearly Report."""

import sqlite3
from contextlib import closing

import matplotlib
import pandas as pd
import pytest
from openpyxl import load_workbook

matplotlib.use("Agg")

import matplotlib.pyplot as plt  # noqa: E402

COLUMNS = ["contribution", "welfare", "fine", "joining", "repayment", "total"]


@pytest.fixture
def db(work):
    """A small book: four members, two of them with the same name, and payments in 2025, 2026 and 2027."""
    with closing(sqlite3.connect(":memory:")) as connection:
        connection.executescript((work / "schema.sql").read_text(encoding="utf-8"))
        people = [(1, "Kevin Mutua", "104"), (2, "Halima Yusuf", "105"), (3, "Musa Hassan", "112"),
                  (4, "Halima Yusuf", "150")]  # fmt: skip
        connection.executemany("INSERT INTO members VALUES (?, ?, ?)", people)
        rows = [(1, "2025-12-31", 500, "contribution"), (1, "2026-01-01", 500, "contribution"),
                (1, "2026-01-10", 50, "fine"), (2, "2026-01-10", 500, "contribution"),
                (2, "2026-01-10", 100, "welfare"), (4, "2026-12-31", 700, "contribution"),
                (2, "2027-01-01", 500, "contribution")]  # fmt: skip
        connection.executemany("INSERT INTO payments (member_id, paid_on, amount, kind) VALUES (?, ?, ?, ?)", rows)
        connection.commit()
        yield connection
    plt.close("all")


@pytest.fixture
def members():
    return pd.DataFrame({"id": [1, 2, 3, 4], "name": ["Kevin Mutua", "Halima Yusuf", "Musa Hassan", "Halima Yusuf"]})


@pytest.fixture
def payments():
    """The payments of 2026 in the small book, as read_year should give them."""
    rows = [(1, "2026-01", "contribution", 500), (1, "2026-01", "fine", 50), (2, "2026-01", "contribution", 500),
            (2, "2026-01", "welfare", 100), (4, "2026-12", "contribution", 700)]  # fmt: skip
    return pd.DataFrame(rows, columns=["member_id", "month", "kind", "amount"])


def test_read_members(load, db, members):
    pd.testing.assert_frame_equal(load("tables.py").read_members(db), members)


def test_read_year(load, db, payments):
    found = load("tables.py").read_year(db, 2026)
    assert len(found) == 5, "the first and the last day of the year count, and the other years don't"
    pd.testing.assert_frame_equal(found, payments)


def test_member_table(load, members, payments):
    table = load("tables.py").member_table(payments, members)
    assert table.columns.tolist() == ["name", *COLUMNS]
    assert table.values.tolist() == [
        ["Kevin Mutua", 500, 0, 50, 0, 0, 550],
        ["Halima Yusuf", 500, 100, 0, 0, 0, 600],
        ["Musa Hassan", 0, 0, 0, 0, 0, 0],
        ["Halima Yusuf", 700, 0, 0, 0, 0, 700],
    ], "every member has a row of their own, also without payments, and also with a name that's there twice"


def test_month_table(load, payments):
    table = load("tables.py").month_table(payments, 2026)
    assert table.columns.tolist() == ["month", *COLUMNS]
    assert table["month"].tolist() == [f"2026-{n:02d}" for n in range(1, 13)], "all 12 months should be there"
    assert table["total"].tolist() == [1150, *[0] * 10, 700]
    assert table["fine"].tolist() == [50, *[0] * 11]


def test_check_totals(load, payments):
    check_totals = load("report.py").check_totals
    good, bad = pd.DataFrame({"total": [1150, 700]}), pd.DataFrame({"total": [1150]})
    assert check_totals(payments, [good, good]) == 1850
    with pytest.raises(ValueError, match="1,150"):
        check_totals(payments, [good, bad])


def test_draw_months(load):
    months = pd.DataFrame({"month": ["2026-01", "2026-02"], "contribution": [5500, 6000], "total": [9000, 9000]})
    axes = load("report.py").draw_months(months, 2026).axes[0]
    assert [bar.get_height() for bar in axes.patches] == [5500, 6000]
    assert "2026" in axes.get_title(), "the title should name the year"
    assert axes.get_ylabel(), "the numbers at the side have no label"
    assert axes.get_ylim()[0] == 0


def test_save_workbook(load, work):
    one = pd.DataFrame({"name": ["Kevin Mutua"], "fine": [50], "total": [1550]})
    two = pd.DataFrame({"month": ["2026-01"], "fine": [50], "total": [1550]})
    load("report.py").save_workbook(one, two, work / "test.xlsx")
    book = load_workbook(work / "test.xlsx")
    assert book.sheetnames == ["Members", "Months"]
    assert list(book["Members"].values) == [("name", "fine", "total"), ("Kevin Mutua", 50, 1550)]
    assert [book[s]["C2"].number_format for s in book.sheetnames] == ["#,##0"] * 2, "amounts should look like 1,550"
    assert [book[s].freeze_panes for s in book.sheetnames] == ["A2"] * 2, "the headings should stay in view"


def test_make_report(load, db, work):
    folder = work / "reports" / "2026"
    assert load("report.py").make_report(db, 2026, folder) == 1850
    assert sorted(p.name for p in folder.iterdir()) == ["chart.png", "report.xlsx", "summary.csv"]
    summary = pd.read_csv(folder / "summary.csv")
    assert summary.columns.tolist() == ["name", *COLUMNS]
    assert summary["total"].tolist() == [550, 600, 0, 700]
    assert (folder / "chart.png").read_bytes().startswith(b"\x89PNG")
    assert load_workbook(folder / "report.xlsx")["Months"]["G13"].value == 700
    assert load("report.py").make_report(db, 2026, folder) == 1850, "making the report again should work"


def test_no_report_without_payments(load, db, work):
    with pytest.raises(ValueError, match="2019"):
        load("report.py").make_report(db, 2019, work / "r")
    assert not (work / "r").exists(), "there's nothing to report, so there shouldn't be a folder"


def test_a_new_kind_of_payment_is_noticed(load, db, work):
    db.execute("INSERT INTO payments (member_id, paid_on, amount, kind) VALUES (3, '2026-06-13', 900, 'gift')")
    with pytest.raises(ValueError, match="1,850"):
        load("report.py").make_report(db, 2026, work / "r")
    assert not (work / "r").exists(), "check the totals before you write anything"


def test_the_program(run, work):
    assert "KES 95,350 came in during 2026" in run("report.py", "2026", timeout=30).ok().out
    summary = pd.read_csv(work / "report-2026" / "summary.csv", index_col="name")
    assert summary.loc["Halima Yusuf", "total"] == 17100
    failed = run("report.py", "2019", timeout=30)
    assert failed.code == 1
    assert "no payments in 2019" in failed.err


def test_kata_change(load):
    change = load("kata.py").change
    assert change(50000, 56000) == "+12%"
    assert change(1000, 970) == "-3%"
    assert change(1000, 0) == "-100%"
    assert change(69500, 69600) == "no change"
    assert change(0, 500) == "new"
    assert change(0, 0) == "no change"
