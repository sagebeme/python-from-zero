"""Day 15: Return Is Not Print."""

NOTHING = "the function gave back None: it needs `return`, not `print`"


def test_fix_me(run, load):
    assert run("fix_me.py").ok().lines == ["Fines: KES 100"]
    fine_for = load("fix_me.py").fine_for
    assert fine_for(1) == 50
    assert fine_for(0) == 0


def test_interest(load):
    interest = load("loans.py").interest
    assert interest(9000) is not None, NOTHING
    assert interest(9000) == 900
    assert interest(1255) == 125, "whole shillings: use // and not /"
    assert isinstance(interest(9000), int), "whole shillings: use // and not /"


def test_to_repay(load):
    to_repay = load("loans.py").to_repay
    assert to_repay(9000) is not None, NOTHING
    assert to_repay(9000) == 9900
    assert to_repay(500) == 550


def test_can_borrow(load):
    can_borrow = load("loans.py").can_borrow
    assert can_borrow(3000, 5000) is not None, NOTHING
    assert can_borrow(3000, 5000) is True
    assert can_borrow(3000, 9000) is True, "exactly three times the savings is allowed"
    assert can_borrow(3000, 9001) is False


def test_nothing_is_printed(load, capsys):
    loans = load("loans.py")
    capsys.readouterr()
    assert [loans.interest(1000), loans.to_repay(1000), loans.can_borrow(500, 1000)] == [100, 1100, True]
    assert capsys.readouterr().out == "", "these functions should return their answer and print nothing"


def test_kata_the_fourth_month(load):
    late_fine = load("kata.py").late_fine
    assert late_fine(4) is not None, NOTHING
    assert late_fine(1) == 0
    assert late_fine(3) == 0, "the third month is still in time"
    assert late_fine(4) == 200
    assert late_fine(6) == 600
