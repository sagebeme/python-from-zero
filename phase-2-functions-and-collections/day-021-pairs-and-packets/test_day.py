"""Day 21: Pairs and Packets."""

import pytest


def test_loan_cost(load):
    loan_cost = load("pairs.py").loan_cost
    assert loan_cost(9000) == (900, 9900), "return the interest first, then the total"
    assert loan_cost(1255) == (125, 1380)


def test_share(load):
    share = load("pairs.py").share
    assert share(6500, 12) == (541, 8)
    assert share(6000, 12) == (500, 0)
    assert share(5, 12) == (0, 5)


def test_total_paid(load):
    total_paid = load("pairs.py").total_paid
    payments = [("Halima", 1500), ("Kevin", 500), ("Halima", 700)]
    assert total_paid(payments, "Halima") == 2200, "Halima paid twice: add the amounts up"
    assert total_paid(payments, "Kevin") == 500
    assert total_paid(payments, "Musa") == 0
    assert total_paid([], "Musa") == 0


def test_pair_up(load):
    pair_up = load("pairs.py").pair_up
    assert pair_up(["Halima", "Kevin"], [1500, 500]) == [("Halima", 1500), ("Kevin", 500)]
    assert pair_up([], []) == []


def test_pair_up_with_one_missing(load):
    pair_up = load("pairs.py").pair_up
    with pytest.raises(ValueError):  # nobody's money may disappear without a word: strict=True
        pair_up(["Halima", "Kevin", "Musa"], [1500, 500])


def test_kata_most_and_least(load):
    most_and_least = load("kata.py").most_and_least
    assert most_and_least([("Kevin", 200), ("Halima", 1500), ("Njeri", 500)]) == ("Halima", "Kevin")
    assert most_and_least([("Musa", 500)]) == ("Musa", "Musa")
    equal = [("Zawadi", 500), ("Baraka", 500)]
    assert most_and_least(equal) == ("Zawadi", "Zawadi"), "when they paid the same, the first one counts"
