"""Day 42: Project: The Statement Reader."""

import csv
from datetime import date, datetime

import pytest

GOOD = (
    "TLC4K7QX2M Confirmed. You have received Ksh1,500.00 from HALIMA YUSUF 0700000105 on 12/12/26 at 1:41 PM. "
    "New M-PESA balance is Ksh23,400.00."
)
HALIMA = {
    "code": "TLC4K7QX2M",
    "amount": 1500,
    "name": "Halima Yusuf",
    "phone": "0700000105",
    "when": datetime(2026, 12, 12, 13, 41),
}
KEVIN = {**HALIMA, "code": "TLB1111111", "amount": 500, "name": "Kevin Mutua", "when": datetime(2026, 12, 11, 9, 5)}


def rows_of(path):
    with open(path, encoding="utf-8", newline="") as file:
        return list(csv.reader(file))


# reader.py


def test_read_message(load):
    assert load("reader.py").read_message(GOOD) == HALIMA


def test_read_message_says_why_not(load):
    reader = load("reader.py")
    for text in ("Habari Mama", GOOD.replace("received", "sent"), GOOD.replace("1,500.00", "1,500.50")):
        with pytest.raises(reader.BadMessage, match="not a payment message"):
            reader.read_message(text)
    with pytest.raises(reader.BadMessage, match="impossible date"):
        reader.read_message(GOOD.replace("12/12/26", "31/11/26"))


def test_read_messages(load):
    lines = [GOOD + "\n", "\n", "Habari Mama\n", GOOD.replace("TLC4K7QX2M", "TLC9999999") + "\n"]
    payments, rejected, repeats = load("reader.py").read_messages(lines)
    assert [payment["code"] for payment in payments] == ["TLC4K7QX2M", "TLC9999999"]
    assert rejected == [{"line": 3, "reason": "not a payment message", "text": "Habari Mama"}]
    assert repeats == 0


def test_the_same_code_counts_once(load):
    payments, rejected, repeats = load("reader.py").read_messages([GOOD, GOOD, GOOD])
    assert payments == [HALIMA], "the same message three times is still one payment"
    assert rejected == []
    assert repeats == 2


def test_a_changed_message_is_set_aside(load):
    changed = GOOD.replace("1,500.00", "15,000.00")
    payments, rejected, repeats = load("reader.py").read_messages([GOOD, changed])
    assert payments == [HALIMA], "keep the first one"
    assert rejected == [{"line": 2, "reason": "code used before with other details", "text": changed}]
    assert repeats == 0


# report.py


def test_total_by_member(load):
    total_by_member = load("report.py").total_by_member
    assert total_by_member([HALIMA, KEVIN, HALIMA]) == {"Halima Yusuf": 3000, "Kevin Mutua": 500}
    assert total_by_member([]) == {}


def test_write_payments(load, work):
    load("report.py").write_payments("out.csv", [HALIMA, KEVIN])
    assert rows_of(work / "out.csv") == [
        ["when", "code", "name", "phone", "amount"],
        ["2026-12-11 09:05", "TLB1111111", "Kevin Mutua", "0700000105", "500"],
        ["2026-12-12 13:41", "TLC4K7QX2M", "Halima Yusuf", "0700000105", "1500"],
    ]


def test_write_rejected(load, work):
    write_rejected = load("report.py").write_rejected
    write_rejected("bad.txt", [{"line": 5, "reason": "impossible date", "text": "abc"}])
    assert (work / "bad.txt").read_text(encoding="utf-8") == "Line 5 (impossible date): abc\n"
    write_rejected("bad.txt", [])
    assert (work / "bad.txt").read_text(encoding="utf-8") == "", "with nothing rejected, the file should be empty"


def test_summary(load):
    assert load("report.py").summary([KEVIN, HALIMA], [{}, {}], 3) == [
        "Halima Yusuf: KES 1,500",
        "Kevin Mutua: KES 500",
        "Total: KES 2,000 in 2 payments",
        "Set aside: 2",
        "Repeated: 3",
    ]
    assert load("report.py").summary([], [], 0)[0] == "Total: KES 0 in 0 payments"


# statement.py


def test_statement(run, work):
    assert run("statement.py", "messages.txt").ok().lines == [
        "Atieno Odhiambo: KES 500",
        "Baraka Mwangi: KES 600",
        "Halima Yusuf: KES 500",
        "Kevin Mutua: KES 1,500",
        "Njeri Kamau: KES 500",
        "Total: KES 3,600 in 6 payments",
        "Set aside: 4",
        "Repeated: 1",
    ]
    assert len(rows_of(work / "payments.csv")) == 7, "payments.csv should have the headings and 6 payments"
    rejected = (work / "rejected.txt").read_text(encoding="utf-8").splitlines()
    assert [line.split(":")[0] for line in rejected] == [
        "Line 5 (not a payment message)",
        "Line 8 (code used before with other details)",
        "Line 9 (not a payment message)",
        "Line 12 (impossible date)",
    ]


def test_statement_other_files(run, work):
    (work / "one.txt").write_text(GOOD, encoding="utf-8")
    run("statement.py", "one.txt", "--csv", "a.csv", "--rejected", "b.txt").ok()
    assert (work / "a.csv").is_file() and (work / "b.txt").is_file()
    assert not (work / "payments.csv").exists(), "with --csv a.csv, there should be no payments.csv"


def test_statement_missing_file(run, work):
    result = run("statement.py", "nothing.txt")
    assert result.code == 1
    assert "nothing.txt" in result.err and "Traceback" not in result.err
    assert not (work / "payments.csv").exists(), "write nothing when there's nothing to read"


def test_kata_the_biggest_day(load):
    busiest_day = load("kata.py").busiest_day
    assert busiest_day([HALIMA, KEVIN]) == date(2026, 12, 12)
    assert busiest_day([HALIMA, KEVIN, KEVIN, KEVIN]) == date(2026, 12, 11), "the 11th has 1,500 too, and it's earlier"
    assert busiest_day([KEVIN]) == date(2026, 12, 11)
    assert busiest_day([]) is None
