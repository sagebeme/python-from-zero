"""Day 23: A Table of Members."""

import pytest


@pytest.fixture
def members():
    return [
        {"name": "Njeri Kamau", "phone": "0700000103", "savings": 6000},
        {"name": "Kevin Mutua", "phone": "0700000104", "savings": 1500},
        {"name": "Halima Yusuf", "phone": "0700000105", "savings": 4500},
    ]


def test_find(load, members):
    find = load("table.py").find
    assert find(members, "0700000105") == members[2]
    assert find(members, "0700000105") is members[2], "return the row itself, not a copy"
    assert find(members, "0700000103") is members[0]
    assert find(members, "0700000199") is None


def test_total_savings(load, members):
    total_savings = load("table.py").total_savings
    assert total_savings(members) == 12000
    assert total_savings([]) == 0


def test_below(load, members):
    below = load("table.py").below
    assert below(members, 5000) == ["Kevin Mutua", "Halima Yusuf"], "return the names, not the whole rows"
    assert below(members, 1500) == [], "less than the amount: exactly 1,500 isn't below 1,500"


def test_group_by_month(load):
    group_by_month = load("table.py").group_by_month
    payments = [
        {"name": "Halima", "month": "October", "amount": 500},
        {"name": "Kevin", "month": "November", "amount": 500},
        {"name": "Njeri", "month": "October", "amount": 700},
    ]
    assert group_by_month(payments) == {"October": ["Halima", "Njeri"], "November": ["Kevin"]}
    assert group_by_month([]) == {}


def test_kata_turn_the_table(load, members):
    columns = load("kata.py").columns
    assert columns(members) == {
        "name": ["Njeri Kamau", "Kevin Mutua", "Halima Yusuf"],
        "phone": ["0700000103", "0700000104", "0700000105"],
        "savings": [6000, 1500, 4500],
    }
    assert columns([]) == {"name": [], "phone": [], "savings": []}, "without members, the lists are there but empty"
