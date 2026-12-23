"""Day 26: Put Them in Order."""

import pytest


@pytest.fixture
def members():
    return [
        {"name": "Musa Hassan", "phone": "0700000112", "savings": 1500},
        {"name": "Njeri Kamau", "phone": "0700000103", "savings": 6000},
        {"name": "achieng Were", "phone": "0700000106", "savings": 700},
        {"name": "Kevin Mutua", "phone": "0700000104", "savings": 1500},
    ]


def names_of(members):
    assert members is not None, "the function gave back None: is a `return` missing, or did you use .sort()?"
    return [member["name"] for member in members]


def test_fix_me(run):
    assert run("fix_me.py").ok().lines == ["['Baraka', 'Halima', 'Zawadi']", "3 names"]


def test_by_name(load, members):
    by_name = load("order.py").by_name
    before = names_of(members)
    wanted = ["achieng Were", "Kevin Mutua", "Musa Hassan", "Njeri Kamau"]
    assert names_of(by_name(members)) == wanted, "a small first letter shouldn't matter"
    assert names_of(members) == before, "return a new list, and leave the old one as it is"


def test_by_savings(load, members):
    by_savings = load("order.py").by_savings
    wanted = ["Njeri Kamau", "Kevin Mutua", "Musa Hassan", "achieng Were"]
    assert names_of(by_savings(members)) == wanted, "the most first, and Kevin before Musa because they're equal"
    assert names_of(members)[0] == "Musa Hassan", "return a new list, and leave the old one as it is"
    assert by_savings([]) == []


def test_top(load, members):
    top = load("order.py").top
    assert top(members, 2) == ["Njeri Kamau", "Kevin Mutua"]
    assert len(top(members, 10)) == 4, "when there are fewer, return them all"


def test_kata_by_family_name(load):
    by_last_name = load("kata.py").by_last_name
    names = ["Halima Yusuf", "Zawadi Ali", "Musa Hassan"]
    assert by_last_name(names) == ["Zawadi Ali", "Musa Hassan", "Halima Yusuf"]
    assert by_last_name(["Wanjiku Njoroge", "Baraka Njoroge"]) == ["Baraka Njoroge", "Wanjiku Njoroge"]
    assert by_last_name([]) == []
