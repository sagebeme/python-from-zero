"""Day 63: Group and Clean."""

import pandas as pd
import pytest

HALIMA, KEVIN = "0700000105", "0700000104"


@pytest.fixture
def tidy(load):
    return load("tidy.py")


@pytest.fixture
def raw():
    rows = [
        ("2026-11-14", HALIMA, " Contribution", 500, "TAAAAAAAA1"),
        ("2026-11-14", HALIMA, "contribution", 500, "TAAAAAAAA1"),  # the same code: typed twice
        ("2026-11-14", KEVIN, "FINE ", 50, None),
        ("2026-12-12", KEVIN, "fine", 50, None),  # cash, like the one before: a different payment
        ("2026-12-12", KEVIN, "welfare", None, "TAAAAAAAA2"),
        ("2026-12-12", HALIMA, "contribution", 500, "TAAAAAAAA3"),
    ]
    table = pd.DataFrame(rows, columns=["paid_on", "phone", "kind", "amount", "code"])
    return table.assign(paid_on=pd.to_datetime(table["paid_on"]))


@pytest.fixture
def good(raw):
    """What clean should give, made by the test."""
    return raw.loc[[0, 2, 3, 5]].assign(kind=["contribution", "fine", "fine", "contribution"]).astype({"amount": int})


def test_clean_tidies_the_kinds(tidy, raw):
    good, unclear = tidy.clean(raw)
    assert sorted(set(good["kind"])) == ["contribution", "fine"]
    assert unclear["kind"].tolist() == ["welfare"]


def test_clean_drops_a_repeated_code(tidy, raw):
    good, _ = tidy.clean(raw)
    assert (good["code"] == "TAAAAAAAA1").sum() == 1, "the payment that was typed twice should be there once"


def test_clean_keeps_all_the_cash(tidy, raw):
    good, _ = tidy.clean(raw)
    assert good["code"].isna().sum() == 2, "a missing code isn't a repeated code: both cash payments should stay"


def test_clean_sets_missing_amounts_aside(tidy, raw):
    good, unclear = tidy.clean(raw)
    assert unclear.index.tolist() == [4]
    assert good["amount"].tolist() == [500, 50, 50, 500]
    assert pd.api.types.is_integer_dtype(good["amount"]), "money should be whole numbers again"


def test_clean_leaves_the_raw_table_alone(tidy, raw):
    before = raw.copy()
    good, _ = tidy.clean(raw)
    assert len(good) == 4
    pd.testing.assert_frame_equal(raw, before)


def test_member_totals(tidy, good):
    members = pd.DataFrame({"name": ["Musa Hassan", "Kevin Mutua", "Halima Yusuf"], "phone": ["07", KEVIN, HALIMA]})
    table = tidy.member_totals(good, members)
    assert table.columns.tolist() == ["name", "total"]
    assert table["name"].tolist() == ["Musa Hassan", "Kevin Mutua", "Halima Yusuf"], "every member, in the same order"
    assert table["total"].tolist() == [0, 100, 1000]
    assert pd.api.types.is_integer_dtype(table["total"]), "the totals should be whole numbers"


def test_month_table(tidy, good):
    table = tidy.month_table(good)
    assert table.index.tolist() == ["2026-11", "2026-12"]
    assert table["contribution"].tolist() == [500, 500]
    assert table["fine"].tolist() == [50, 50]


def test_month_table_has_zeros_and_no_gaps(tidy, good):
    table = tidy.month_table(good.drop(index=3))
    assert table.loc["2026-12", "fine"] == 0, "a month without fines should show 0, not NaN"


def test_the_program(run):
    lines = run("tidy.py", timeout=30).ok().lines
    assert lines[0] == "80 rows: 75 good, 3 without an amount"
    assert lines[-1] == "Total: KES 21,200"


def test_kata_shares(load, good):
    shares = load("kata.py").shares(good)
    assert shares == {"contribution": 90.9, "fine": 9.1}
    assert list(shares) == ["contribution", "fine"], "the biggest share comes first"
