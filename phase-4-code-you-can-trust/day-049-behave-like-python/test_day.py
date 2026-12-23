"""Day 49: Behave Like Python."""

import pytest


def test_how_money_is_shown(load):
    Money = load("money.py").Money
    assert str(Money(1500)) == "KES 1,500"
    assert f"{Money(23400)}" == "KES 23,400"
    assert repr(Money(1500)) == "Money(1500)"
    assert str([Money(500), Money(50)]) == "[Money(500), Money(50)]", "a list shows its things with __repr__"


def test_equal_money(load):
    Money = load("money.py").Money
    assert Money(500) == Money(500)
    assert Money(500) != Money(50)
    assert (Money(500) == 500) is False, "Money and a plain number are different things"
    assert (Money(500) == "500") is False


def test_sorting_money(load):
    Money = load("money.py").Money
    assert Money(50) < Money(500)
    assert not Money(500) < Money(500)
    assert sorted([Money(500), Money(50), Money(100)]) == [Money(50), Money(100), Money(500)]
    assert max([Money(50), Money(500)]) == Money(500)
    with pytest.raises(TypeError):
        _ = Money(50) < 500


def test_adding_money(load):
    Money = load("money.py").Money
    fine, payment = Money(50), Money(500)
    assert fine + payment == Money(550)
    assert (fine, payment) == (Money(50), Money(500)), "adding must not change the two amounts"
    assert sum([fine, payment, fine], Money(0)) == Money(600)
    with pytest.raises(TypeError):
        _ = fine + 500


def test_the_book_has_a_length(load):
    book = load("book.py").MembersBook()
    assert len(book) == 0
    book.add("Halima Yusuf")
    book.add("Kevin Mutua")
    assert len(book) == 2


def test_the_book_works_in_a_loop(load):
    book = load("book.py").MembersBook()
    for name in ("Njeri Kamau", "Halima Yusuf", "Kevin Mutua"):
        book.add(name)
    assert [name for name in book] == ["Njeri Kamau", "Halima Yusuf", "Kevin Mutua"]
    assert sorted(book) == ["Halima Yusuf", "Kevin Mutua", "Njeri Kamau"]
    assert "Kevin Mutua" in book
    assert "Kevin" not in book


def test_nobody_is_in_the_book_twice(load):
    book = load("book.py").MembersBook()
    book.add("Halima Yusuf")
    with pytest.raises(ValueError):
        book.add("Halima Yusuf")
    assert len(book) == 1


def test_kata_the_longest_meeting(load):
    Duration = load("kata.py").Duration
    assert str(Duration(65)) == "1:05"
    assert str(Duration(45)) == "0:45"
    assert str(Duration(120)) == "2:00"
    meetings = [Duration(65), Duration(150), Duration(90)]
    assert str(max(meetings)) == "2:30"
    assert str(sum(meetings, Duration(0))) == "5:05"
    assert meetings[0].minutes == 65, "adding must not change the durations"
