"""Day 54: Project: The Loan Book.

Your tests are tested too: they run against the right code, and then against code with a mistake put in on purpose.
"""

import random
import shutil
from concurrent.futures import ThreadPoolExecutor
from datetime import date, timedelta
from pathlib import Path

import pytest

SOLUTION = Path(__file__).parent / "solution"
CODE = ("months.py", "loans.py")
GIVEN = date(2026, 12, 12)


@pytest.fixture
def module(load):
    return load("loans.py")


@pytest.fixture
def book(module):
    return module.LoanBook({"Halima Yusuf": 4000, "Kevin Mutua": 1500, "Musa Hassan": 0})


@pytest.mark.parametrize(
    "day, months, later",
    [
        (date(2026, 10, 10), 0, date(2026, 10, 10)),
        (date(2026, 1, 10), 3, date(2026, 4, 10)),
        (date(2026, 9, 10), 3, date(2026, 12, 10)),
        (date(2026, 12, 12), 3, date(2027, 3, 12)),
        (date(2026, 11, 30), 3, date(2027, 2, 28)),
        (date(2027, 11, 29), 3, date(2028, 2, 29)),
        (date(2026, 8, 31), 3, date(2026, 11, 30)),
        (date(2026, 11, 30), 25, date(2028, 12, 30)),
    ],
)
def test_add_months(load, day, months, later):
    assert load("months.py").add_months(day, months) == later


def test_a_new_loan(book):
    loan = book.lend("Halima Yusuf", 9000, GIVEN)
    assert (loan.member, loan.amount, loan.given) == ("Halima Yusuf", 9000, GIVEN)
    assert (loan.interest, loan.due) == (900, date(2027, 3, 12))
    assert book.loans == (loan,)
    assert book.owed("Halima Yusuf", GIVEN) == 9900
    assert book.owed("Halima Yusuf", GIVEN - timedelta(days=1)) == 0, "the day before, she had no loan"
    assert book.owed("Kevin Mutua", GIVEN) == 0


def test_never_1_more_than_three_times_the_savings(module, book):
    for member, amount in [("Halima Yusuf", 12001), ("Kevin Mutua", 4501), ("Musa Hassan", 1), ("A Stranger", 100)]:
        with pytest.raises(module.LoanRefused):
            book.lend(member, amount, GIVEN)
    assert book.loans == ()
    assert book.lend("Halima Yusuf", 12000, GIVEN).amount == 12000, "exactly three times is allowed"


def test_never_2_two_open_loans(module, book):
    book.lend("Halima Yusuf", 1000, GIVEN)
    book.lend("Kevin Mutua", 1000, GIVEN)
    book.repay("Halima Yusuf", 1099, GIVEN)
    with pytest.raises(module.LoanRefused):
        book.lend("Halima Yusuf", 100, GIVEN)
    assert book.repay("Halima Yusuf", 1, GIVEN) == 0
    book.lend("Halima Yusuf", 2000, GIVEN)
    assert book.owed("Halima Yusuf", GIVEN) == 2200
    assert len(book.loans) == 3, "paid loans stay in the book"


def test_never_3_interest_twice(book):
    loan = book.lend("Halima Yusuf", 1505, GIVEN)
    assert loan.interest == 150, "10 percent of 1,505 is 150.5, and part of a shilling is dropped"
    assert isinstance(loan.interest, int)
    assert book.repay("Halima Yusuf", 1000, date(2027, 1, 9)) == 655
    assert book.repay("Halima Yusuf", 100, date(2027, 2, 13)) == 555
    assert book.owed("Halima Yusuf", date(2027, 3, 12)) == 555, "interest is added once, not each month"


def test_never_4_a_fine_too_early(book):
    loan = book.lend("Halima Yusuf", 9000, GIVEN)
    fines = {date(2027, 1, 1): 0, date(2027, 3, 12): 0, date(2027, 3, 13): 200, date(2027, 4, 12): 200,
             date(2027, 4, 13): 400, date(2027, 12, 12): 1800, date(2027, 12, 13): 2000}  # fmt: skip
    assert {day: loan.fines(day) for day in fines} == fines
    assert loan.owed(date(2027, 4, 13)) == 10300


def test_never_4_a_fine_too_early_at_the_end_of_a_month(book):
    loan = book.lend("Halima Yusuf", 9000, date(2026, 11, 30))
    fines = {date(2027, 2, 28): 0, date(2027, 3, 1): 200, date(2027, 3, 30): 200, date(2027, 3, 31): 400}
    assert {day: loan.fines(day) for day in fines} == fines, "count the months from the day the loan was given"


def test_never_4_a_fine_after_it_was_paid(book):
    loan = book.lend("Halima Yusuf", 9000, GIVEN)
    assert book.repay("Halima Yusuf", 10100, date(2027, 3, 13)) == 0
    assert loan.cleared == date(2027, 3, 13)
    assert loan.fines(date(2028, 1, 1)) == 200
    assert book.owed("Halima Yusuf", date(2028, 1, 1)) == 0
    assert book.owed("Halima Yusuf", date(2027, 3, 12)) == 9900, "the day before she paid, she still owed it"


def test_never_5_less_than_nothing(module, book):
    loan = book.lend("Halima Yusuf", 1000, GIVEN)
    with pytest.raises(module.LoanRefused):
        book.repay("Halima Yusuf", 1101, GIVEN)
    assert (loan.payments, loan.cleared) == ([], None), "a refused repayment has left a trace"
    with pytest.raises(module.LoanRefused):
        book.repay("Kevin Mutua", 1, GIVEN)
    book.repay("Halima Yusuf", 1100, GIVEN)
    with pytest.raises(module.LoanRefused):
        book.repay("Halima Yusuf", 1, GIVEN)


def test_never_6_backwards_in_time(module, book):
    book.lend("Halima Yusuf", 1000, GIVEN)
    book.repay("Halima Yusuf", 100, GIVEN + timedelta(days=5))
    for day in (GIVEN, GIVEN + timedelta(days=4)):
        with pytest.raises(module.LoanRefused):
            book.repay("Halima Yusuf", 100, day)
        with pytest.raises(module.LoanRefused):
            book.lend("Kevin Mutua", 100, day)
    with pytest.raises(module.LoanRefused):
        book.repay("Halima Yusuf", 9999, GIVEN + timedelta(days=90))
    book.repay("Halima Yusuf", 100, GIVEN + timedelta(days=5))  # something refused doesn't move the last day


@pytest.mark.parametrize("amount", [0, -500, 99.5])
def test_never_7_a_trace_of_something_refused(module, book, amount):
    with pytest.raises(module.LoanRefused):
        book.lend("Halima Yusuf", amount, GIVEN)
    assert book.loans == ()
    book.lend("Halima Yusuf", 1000, GIVEN)
    with pytest.raises(module.LoanRefused):
        book.repay("Halima Yusuf", amount, GIVEN)
    assert book.owed("Halima Yusuf", GIVEN) == 1100


def test_the_book_keeps_its_own_savings(module):
    savings = {"Halima Yusuf": 4000}
    book = module.LoanBook(savings)
    savings["Halima Yusuf"] = 1000000
    with pytest.raises(module.LoanRefused):
        book.lend("Halima Yusuf", 12001, GIVEN)


def test_five_hundred_random_actions(module, book):
    """Whatever happens, in whatever order, none of the seven things may ever happen."""
    chance = random.Random(54)  # the same "random" numbers each time, so the test is steady
    savings = {"Halima Yusuf": 4000, "Kevin Mutua": 1500, "Musa Hassan": 0}
    today, done = GIVEN, 0
    for _ in range(500):
        day = today + timedelta(days=chance.randint(-3, 20))
        member = chance.choice(list(savings))
        before = {name: book.owed(name, day) for name in savings}
        entries = sum(1 + len(loan.payments) for loan in book.loans)
        amount = chance.choice([before[member], before[member] + 1, chance.randint(-100, 2000), 3 * savings[member]])
        action = chance.choice(["lend", "repay"])
        story = f"{action} {member} {amount} on {day}"
        change = 0
        try:
            if action == "lend":
                book.lend(member, amount, day)
                change = amount + amount * 10 // 100
            else:
                book.repay(member, amount, day)
                change = -amount
        except module.LoanRefused:
            assert sum(1 + len(loan.payments) for loan in book.loans) == entries, f"refused, but written: {story}"
        else:
            assert day >= today, f"written backwards in time: {story}"
            today, done = day, done + 1
        after = {name: book.owed(name, day) for name in savings}
        assert after == {**before, member: before[member] + change}, f"somebody owes the wrong amount after: {story}"
        assert min(after.values()) >= 0, f"somebody owes less than nothing after: {story}"
        for loan in book.loans:
            assert loan.amount <= 3 * savings[loan.member], f"too much was lent: {story}"
            assert loan.amount + loan.interest + loan.fines(today) == loan.paid(today) + loan.owed(today)
        for name in savings:
            still_open = [loan for loan in book.loans if loan.member == name and loan.cleared is None]
            assert len(still_open) <= 1, f"{name} has two open loans after: {story}"
            assert bool(still_open) == (book.owed(name, today) > 0)
    assert done > 50, "almost everything was refused"


def test_report(run):
    assert run("report.py").ok().lines == [
        "2026-12-12  Halima borrows KES 9,000. Interest: KES 900. Due: 2027-03-12",
        "2027-02-13  She pays KES 6,000. Still owed: KES 3,900",
        "2027-03-12  Fines: KES 0. Owed: KES 3,900",
        "2027-03-13  Fines: KES 200. Owed: KES 4,100",
        "2027-04-13  Fines: KES 400. Owed: KES 4,300",
        "2027-04-13  Refused: Halima Yusuf owes 4300 shillings, not 5000",
        "2027-04-13  She pays KES 4,300. Still owed: KES 0",
    ]


MISTAKES = {  # what goes wrong: (file, what the right code says, what the wrong code says)
    "never 1: exactly three times the savings is refused": ("loans.py", "amount > limit", "amount >= limit"),
    "never 1: one shilling more than three times is allowed": ("loans.py", "amount > limit", "amount > limit + 1"),
    "never 2: a second loan is given while the first is open": (
        "loans.py", "if self._open_loan(member) is not None", "if False",
    ),
    "never 2: nobody ever gets a second loan, even after paying": (
        "loans.py", "if self._open_loan(member) is not None", "if any(loan.member == member for loan in self._loans)",
    ),
    "never 3: the interest is forgotten": ("loans.py", "self.amount * 10 // 100", "0"),
    "never 4: there's a fine on the due date itself": (
        "loans.py", "while today > add_months", "while today >= add_months",
    ),
    "never 4: there's only one fine, however late it is": (
        "loans.py", "while today > add_months", "if today > add_months",
    ),
    "never 4: the fines go on after the loan is paid back": (
        "loans.py", "if self.cleared is not None and", "if False and",
    ),
    "never 5: somebody can pay more than they owe": ("loans.py", "if amount > owed", "if False"),
    "never 6: a repayment or loan can have an earlier date": ("loans.py", "if today < self._last_day", "if False"),
    "never 7: an amount below 0 is written down": (
        "loans.py", "not isinstance(amount, int) or amount <= 0", "amount == 0",
    ),
    "months: 30 November plus three months crashes": ("months.py", "min(day.day, last)", "day.day"),
}  # fmt: skip


def test_your_tests_of_the_loan_book(work, run_their_tests):
    right = {file: (SOLUTION / file).read_text(encoding="utf-8") for file in CODE}
    for file, text in right.items():
        (work / file).write_text(text, encoding="utf-8")
    p = run_their_tests("test_loans.py")
    if p.returncode == 5:
        pytest.fail("There are no tests in test_loans.py yet. Write one for each thing that must never happen", False)
    if p.returncode != 0:
        pytest.fail(f"The loan book is right here, but your tests don't pass:\n{p.stdout}{p.stderr}", False)

    def notices(number, change):
        """Try one mistake in a folder of its own, so that a few can run at the same time."""
        file, old, new = change
        assert old in right[file], f"the course has a mistake: {old!r} isn't in {file}"
        folder = shutil.copytree(work, work.parent / f"mistake{number}" / "work")
        (folder / file).write_text(right[file].replace(old, new), encoding="utf-8")
        return run_their_tests("test_loans.py", folder).returncode != 0

    with ThreadPoolExecutor(4) as pool:
        noticed = list(pool.map(notices, range(len(MISTAKES)), MISTAKES.values()))
    missed = [mistake for mistake, found in zip(MISTAKES, noticed, strict=True) if not found]
    if missed:
        pytest.fail("We put mistakes into the loan book, and your tests still passed. They didn't notice:\n"
                    + "\n".join(f"  - {mistake}" for mistake in missed), False)  # fmt: skip


def test_kata_the_biggest_loan(load):
    biggest_loan = load("kata.py").biggest_loan
    assert biggest_loan(4000, 5000) == 12000, "the savings are the limit here"
    assert biggest_loan(4000, 1000) == 2728, "2,728 and 272 interest is exactly 3,000"
    assert biggest_loan(4000, 1100) == 3000
    assert biggest_loan(0, 1000) == 0
    assert biggest_loan(4000, 0) == 0
