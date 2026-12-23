"""Day 31: Rows and Columns."""

import csv


def rows_of(path):
    with open(path, encoding="utf-8", newline="") as file:
        return list(csv.reader(file))


def test_read_payments(load):
    payments = load("payments.py").read_payments("payments.csv")
    assert len(payments) == 5, "one dictionary for each payment, and none for the headings"
    assert payments[1] == {"date": "2026-12-12", "member": "Kevin", "amount": 500, "note": "late, paid by M-Pesa"}


def test_total_by_member(load):
    total_by_member = load("payments.py").total_by_member
    payments = [
        {"member": "Halima", "amount": 500},
        {"member": "Kevin", "amount": 500},
        {"member": "Halima", "amount": 700},
    ]
    assert total_by_member(payments) == {"Halima": 1200, "Kevin": 500}
    assert total_by_member([]) == {}


def test_write_totals(load, work):
    load("payments.py").write_totals("totals.csv", {"Kevin": 1000, "Halima": 1200, "Ali, Zawadi": 500})
    assert rows_of(work / "totals.csv") == [
        ["member", "total"],
        ["Ali, Zawadi", "500"],
        ["Halima", "1200"],
        ["Kevin", "1000"],
    ]


def test_write_totals_leaves_no_empty_lines(load, work):
    load("payments.py").write_totals("totals.csv", {"Kevin": 1000})
    data = (work / "totals.csv").read_bytes()
    assert b"\r\r\n" not in data and b"\n\n" not in data, 'there are empty lines: open the file with newline=""'
    assert data.count(b"\n") == 2


def test_kata_the_other_comma(load, work):
    (work / "old.csv").write_text('name;note\nHalima;tea, no sugar\nOuma;"a; b"\n', encoding="utf-8")
    load("kata.py").to_commas("old.csv", "new.csv")
    assert rows_of(work / "new.csv") == [["name", "note"], ["Halima", "tea, no sugar"], ["Ouma", "a; b"]]
