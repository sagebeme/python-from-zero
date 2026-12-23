"""Your tests for the loan book. Run them with: python course.py run 54 test_loans.py

What must never happen:
 1. A loan is more than three times the member's savings.
 2. A member has two open loans.
 3. Interest is charged more than once, or not at all.
 4. A fine is added up to the due date, or after the loan is paid back.
 5. Somebody owes less than nothing.
 6. The book is written backwards in time.
 7. Something refused leaves a trace.
"""

import random
from datetime import date, timedelta

import pytest
from loans import LoanBook, LoanRefused
from months import add_months


@pytest.fixture
def book() -> LoanBook:
    """A new book for each test. Halima may borrow up to 12,000, and Kevin up to 4,500."""
    return LoanBook({"Halima Yusuf": 4000, "Kevin Mutua": 1500})


GIVEN = date(2026, 12, 12)
DUE = date(2027, 3, 12)


@pytest.mark.parametrize(
    "day, months, later",
    [
        (date(2026, 12, 12), 3, date(2027, 3, 12)),
        (date(2026, 11, 30), 3, date(2027, 2, 28)),
        (date(2027, 11, 30), 3, date(2028, 2, 29)),
        (date(2026, 8, 31), 3, date(2026, 11, 30)),
        (date(2026, 9, 30), 3, date(2026, 12, 30)),
    ],
)
def test_add_months(day: date, months: int, later: date) -> None:
    assert add_months(day, months) == later


def test_1_never_more_than_three_times_the_savings(book: LoanBook) -> None:
    with pytest.raises(LoanRefused):
        book.lend("Halima Yusuf", 12001, GIVEN)
    assert book.lend("Halima Yusuf", 12000, GIVEN).amount == 12000


def test_2_never_two_open_loans(book: LoanBook) -> None:
    book.lend("Halima Yusuf", 1000, GIVEN)
    with pytest.raises(LoanRefused):
        book.lend("Halima Yusuf", 1000, GIVEN)
    book.repay("Halima Yusuf", 1100, GIVEN)
    book.lend("Halima Yusuf", 2000, GIVEN)
    assert book.owed("Halima Yusuf", GIVEN) == 2200


def test_3_interest_exactly_once(book: LoanBook) -> None:
    book.lend("Halima Yusuf", 9000, GIVEN)
    assert book.owed("Halima Yusuf", GIVEN) == 9900
    assert book.repay("Halima Yusuf", 900, GIVEN) == 9000
    assert book.owed("Halima Yusuf", DUE) == 9000


def test_4_fines_start_after_the_due_date(book: LoanBook) -> None:
    loan = book.lend("Halima Yusuf", 9000, GIVEN)
    days = [DUE, DUE + timedelta(days=1), date(2027, 4, 12), date(2027, 4, 13)]
    assert [loan.fines(day) for day in days] == [0, 200, 200, 400]


def test_4_fines_stop_when_the_loan_is_paid(book: LoanBook) -> None:
    book.lend("Halima Yusuf", 9000, GIVEN)
    assert book.repay("Halima Yusuf", 10100, date(2027, 3, 13)) == 0
    assert book.owed("Halima Yusuf", date(2028, 1, 1)) == 0


def test_5_nobody_pays_too_much(book: LoanBook) -> None:
    book.lend("Halima Yusuf", 1000, GIVEN)
    with pytest.raises(LoanRefused):
        book.repay("Halima Yusuf", 1101, GIVEN)
    assert book.owed("Halima Yusuf", GIVEN) == 1100


def test_6_never_backwards_in_time(book: LoanBook) -> None:
    book.lend("Halima Yusuf", 1000, GIVEN)
    with pytest.raises(LoanRefused):
        book.repay("Halima Yusuf", 100, GIVEN - timedelta(days=1))
    with pytest.raises(LoanRefused):
        book.lend("Kevin Mutua", 100, GIVEN - timedelta(days=1))


@pytest.mark.parametrize("amount", [0, -100])
def test_7_nothing_is_not_an_amount(book: LoanBook, amount: int) -> None:
    with pytest.raises(LoanRefused):
        book.lend("Kevin Mutua", amount, GIVEN)
    assert book.loans == ()
    book.lend("Kevin Mutua", 1000, GIVEN)
    with pytest.raises(LoanRefused):
        book.repay("Kevin Mutua", amount, GIVEN)
    assert book.owed("Kevin Mutua", GIVEN) == 1100


def test_many_random_actions(book: LoanBook) -> None:
    chance = random.Random(54)
    today = GIVEN
    for _ in range(200):
        today += timedelta(days=chance.randint(0, 20))
        member = chance.choice(["Halima Yusuf", "Kevin Mutua"])
        before = book.owed(member, today)
        amount = chance.choice([before, chance.randint(-100, 13000)])
        change = 0
        try:
            if chance.random() < 0.5:
                book.lend(member, amount, today)
                change = amount + amount * 10 // 100
            else:
                book.repay(member, amount, today)
                change = -amount
        except LoanRefused:
            pass
        assert book.owed(member, today) == before + change
        assert book.owed(member, today) >= 0
        assert len([loan for loan in book.loans if loan.member == member and loan.cleared is None]) <= 1


if __name__ == "__main__":
    raise SystemExit(pytest.main([__file__, "-q"]))
