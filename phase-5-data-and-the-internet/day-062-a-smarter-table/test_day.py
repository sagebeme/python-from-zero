"""Day 62: A Smarter Table."""

import pandas as pd
import pytest


@pytest.fixture
def table(load):
    return load("table.py")


@pytest.fixture
def payments():
    return pd.DataFrame(
        {
            "paid_on": pd.to_datetime(["2026-01-10", "2026-02-14", "2026-02-14", "2026-03-14"]),
            "phone": ["0700000105", "0700000104", "0700000105", "0700000104"],
            "kind": ["contribution", "fine", "contribution", "fine"],
            "amount": [500, 50, 500, 100],
            "code": ["TAAAAAAAA1", None, "TAAAAAAAA2", None],
        },
        index=[10, 20, 30, 40],
    )


def test_read_payments(table):
    payments = table.read_payments("payments.csv")
    assert len(payments) == 300
    assert payments["phone"].iloc[0] == "0700000101", "the phone number has lost its first 0"
    assert pd.api.types.is_datetime64_any_dtype(payments["paid_on"]), "paid_on should be a date, not text"
    assert payments["amount"].sum() == 95350


def test_choose(table, payments):
    assert table.choose(payments, "fine", "2026-01-01", "2026-12-31").index.tolist() == [20, 40]
    assert table.choose(payments, "contribution", "2026-01-01", "2026-01-31").index.tolist() == [10]


def test_choose_includes_the_first_and_the_last_day(table, payments):
    assert table.choose(payments, "fine", "2026-02-14", "2026-03-14").index.tolist() == [20, 40]


def test_choose_nothing(table, payments):
    assert len(table.choose(payments, "welfare", "2026-01-01", "2026-12-31")) == 0


def test_with_month(table, payments):
    new = table.with_month(payments)
    assert new["month"].tolist() == ["2026-01", "2026-02", "2026-02", "2026-03"]
    assert "month" not in payments.columns, "the table that was passed in has changed"


def test_correct(table, payments):
    new = table.correct(payments, "TAAAAAAAA2", 400)
    assert new["amount"].tolist() == [500, 50, 400, 100]
    assert payments["amount"].tolist() == [500, 50, 500, 100], "the table that was passed in has changed"


def test_correct_an_unknown_code(table, payments):
    with pytest.raises(ValueError, match="TNOTHERE99"):
        table.correct(payments, "TNOTHERE99", 400)


def test_the_program(run):
    result = run("table.py", timeout=30).ok()
    assert "300 payments, KES 95,350" in result.lines
    assert "Fines from October to December: 8, KES 450" in result.lines


def test_kata_longest_name(load):
    longest_name = load("kata.py").longest_name
    assert longest_name(pd.Series(["Zawadi Ali", "Kiptoo Cheruiyot", "Ouma Okello"])) == "Kiptoo Cheruiyot"
    assert longest_name(pd.Series(["Musa", "Ouma"], index=[7, 3])) == "Musa"
