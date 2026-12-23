"""Day 53: Wrap It."""

import pytest


def test_total_with_any_function(load):
    total = load("tools.py").total
    members = [{"paid": 500, "late": 1}, {"paid": 300, "late": 0}, {"paid": 500, "late": 3}]
    assert total(members, lambda member: member["paid"]) == 1300
    assert total(members, lambda member: member["late"] * 50) == 200
    assert total([], lambda member: member["paid"]) == 0


def test_logged_writes_in_the_diary(load):
    module = load("tools.py")

    @module.logged
    def pay(name, amount, note=""):
        """Take a payment."""
        return f"{name} {amount} {note}"

    assert module.DIARY == [], "nothing was called yet, so the diary must be empty"
    assert pay("Halima", 500, note="December") == "Halima 500 December", "the arguments or the result got lost"
    pay("Kevin", 50)
    assert module.DIARY == ["pay", "pay"]


def test_logged_keeps_the_name_and_docstring(load):
    module = load("tools.py")

    @module.logged
    def pay():
        """Take a payment."""

    assert pay.__name__ == "pay", "use @wraps(function) on the function inside"
    assert pay.__doc__ == "Take a payment."


def test_logged_lets_errors_through(load):
    module = load("tools.py")

    @module.logged
    def refuse():
        raise ValueError("no")

    with pytest.raises(ValueError, match="no"):
        refuse()
    assert module.DIARY == ["refuse"], "write in the diary before the call, or a crash leaves no trace"


def test_all_or_nothing_when_it_goes_well(load):
    all_or_nothing = load("tools.py").all_or_nothing
    book = {"Halima": 1000, "Kevin": 0}
    with all_or_nothing(book):
        book["Halima"] -= 300
        book["Kevin"] += 300
    assert book == {"Halima": 700, "Kevin": 300}


def test_all_or_nothing_when_it_goes_wrong(load):
    all_or_nothing = load("tools.py").all_or_nothing
    book = {"Halima": 1000, "Kevin": 0}
    same_book = book
    with pytest.raises(KeyError):
        with all_or_nothing(book):
            book["Halima"] -= 300
            book["Musa"] = 5
            book["Kevn"] += 300
    assert same_book == {"Halima": 1000, "Kevin": 0}, "the book should be as it was before the block"


def test_kata_remember_the_answer(load):
    asked = []

    @load("kata.py").remember
    def slow_square(number):
        """Return the number times itself."""
        asked.append(number)
        return number * number

    assert [slow_square(4), slow_square(4), slow_square(3), slow_square(4)] == [16, 16, 9, 16]
    assert asked == [4, 3], "it was worked out more than once"
    assert slow_square.__name__ == "slow_square"
    assert [slow_square(0), slow_square(0)] == [0, 0]
    assert asked == [4, 3, 0], "an answer of 0 should be remembered too"


def test_kata_two_functions_have_their_own_answers(load):
    remember = load("kata.py").remember
    double, triple = remember(lambda number: number * 2), remember(lambda number: number * 3)
    assert (double(5), triple(5)) == (10, 15)
