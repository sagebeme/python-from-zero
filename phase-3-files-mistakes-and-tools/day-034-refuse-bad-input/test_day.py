"""Day 34: Refuse Bad Input."""

import pytest


@pytest.fixture
def savings():
    return {"Halima": 9500, "Kevin": 3000}


def test_the_exceptions_are_a_family(load):
    loans = load("loans.py")
    for name in ("UnknownMember", "LoanRefused"):
        assert hasattr(loans, name), f"make a class called {name}"
        assert issubclass(getattr(loans, name), loans.ChamaError), f"{name} should be a kind of ChamaError"


def test_check_amount(load):
    loans = load("loans.py")
    for bad in (0, -500):
        with pytest.raises(loans.ChamaError, match=str(bad)):
            loans.check_amount(bad)
    assert loans.check_amount(1) is None


def test_borrow(load, savings):
    borrow = load("loans.py").borrow
    owed = {}
    assert borrow(savings, owed, "Halima", 9000) == 9900
    assert borrow(savings, owed, "Kevin", 9000) == 9900, "exactly three times the savings is allowed"
    assert owed == {"Halima": 9900, "Kevin": 9900}


def test_borrow_unknown_member(load, savings):
    loans = load("loans.py")
    owed = {}
    with pytest.raises(loans.UnknownMember, match="Brian"):
        loans.borrow(savings, owed, "Brian", 500)
    assert owed == {}


@pytest.mark.parametrize("amount", [0, -1000])
def test_borrow_bad_amount(load, savings, amount):
    loans = load("loans.py")
    owed = {}
    with pytest.raises(loans.ChamaError):
        loans.borrow(savings, owed, "Kevin", amount)
    assert owed == {}, "the loan was refused, but it's in the book"


def test_borrow_too_much(load, savings):
    loans = load("loans.py")
    owed = {}
    with pytest.raises(loans.LoanRefused):
        loans.borrow(savings, owed, "Kevin", 9001)
    assert owed == {}, "the loan was refused, but it's in the book"


def test_borrow_only_one_loan(load, savings):
    loans = load("loans.py")
    owed = {"Kevin": 1100}
    with pytest.raises(loans.LoanRefused):
        loans.borrow(savings, owed, "Kevin", 500)
    assert owed == {"Kevin": 1100}


def test_answer(load, savings):
    loans = load("loans.py")
    owed = {}
    assert loans.answer(savings, owed, "Halima", 9000) == "Halima owes KES 9,900"
    refused = loans.answer(savings, owed, "Brian", 500)
    assert refused.startswith("Sorry: ") and "Brian" in refused
    assert loans.answer(savings, owed, "Kevin", 99999).startswith("Sorry: ")


def test_answer_catches_only_chama_errors(load, savings):
    loans = load("loans.py")
    with pytest.raises(TypeError):  # a text as the amount is a programmer's mistake: it should be seen
        loans.answer(savings, {}, "Kevin", "500")


def test_kata_note_it_and_pass_it_on(load):
    read_count = load("kata.py").read_count
    problems = []
    assert read_count("12", problems) == 12
    assert problems == []
    with pytest.raises(ValueError):
        read_count("twelve", problems)
    assert problems == ["twelve"]
