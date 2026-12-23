"""Day 46: Data That Does Things."""

import pytest


def test_a_new_member(load):
    halima = load("member.py").Member("Halima Yusuf", "0700000105")
    assert halima.name == "Halima Yusuf"
    assert halima.phone == "0700000105"
    assert halima.payments == []


def test_paying(load):
    halima = load("member.py").Member("Halima Yusuf", "0700000105")
    assert halima.total() == 0, "someone who hasn't paid yet has a total of 0"
    halima.pay(500)
    halima.pay(700)
    assert halima.payments == [500, 700]
    assert halima.total() == 1200


def test_a_payment_of_nothing_is_refused(load):
    halima = load("member.py").Member("Halima Yusuf", "0700000105")
    for amount in (0, -500):
        with pytest.raises(ValueError):
            halima.pay(amount)
    assert halima.payments == [], "a refused payment must not be remembered"


def test_each_member_has_their_own_payments(load):
    member = load("member.py")
    halima, kevin = member.Member("Halima Yusuf", "0700000105"), member.Member("Kevin Mutua", "0700000104")
    halima.pay(500)
    assert kevin.payments == [], "Halima paid, and it shows up at Kevin's"
    assert halima.payments == [500]


def test_first_name(load):
    member = load("member.py")
    assert member.Member("Halima Yusuf", "0700000105").first_name() == "Halima"
    assert member.Member("Musa Hassan", "0700000112").first_name() == "Musa"


def test_the_welfare_fund(load):
    fund = load("fund.py").WelfareFund()
    assert fund.balance == 0
    for _ in range(5):
        fund.collect(12)
    assert fund.balance == 6000
    assert fund.help("Kiptoo Cheruiyot") is True
    assert fund.balance == 1000
    assert fund.helped == ["Kiptoo Cheruiyot"]


def test_the_welfare_fund_is_never_overdrawn(load):
    fund = load("fund.py").WelfareFund()
    fund.collect(49)
    assert fund.help("Kiptoo Cheruiyot") is False
    assert (fund.balance, fund.helped) == (4900, []), "nothing may change when there isn't enough"
    fund.collect(1)
    assert fund.help("Kiptoo Cheruiyot") is True, "exactly 5,000 is enough"
    assert fund.balance == 0


def test_fix_me(run):
    assert run("fix_me.py").ok().lines == ["Table 1: ['Halima']", "Table 2: ['Kevin']"]


def test_kata_the_food_queue(load):
    queue = load("kata.py").FoodQueue()
    assert queue.waiting() == 0
    queue.join("Zawadi")
    queue.join("Otieno")
    queue.join("Zawadi")
    assert queue.waiting() == 3
    assert [queue.serve(), queue.serve(), queue.serve()] == ["Zawadi", "Otieno", "Zawadi"]
    assert queue.serve() is None
    assert queue.waiting() == 0
