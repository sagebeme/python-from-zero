"""Umoja's loan book, by rules 5 to 8. Every amount is in whole shillings, and every date is passed in."""

from dataclasses import dataclass, field
from datetime import date

from months import add_months


class LoanRefused(ValueError):
    """The rules don't allow this loan or this repayment. Nothing in the book has changed."""


@dataclass
class Loan:
    """One loan, with its repayments. Only LoanBook changes it."""

    member: str
    amount: int
    given: date
    payments: list[tuple[date, int]] = field(default_factory=list)  # pairs: the day, and how much
    cleared: date | None = None  # the day the last shilling was paid, or None while something is owed

    @property
    def interest(self) -> int:
        """Rule 6: 10 percent of the amount, once. Part of a shilling is dropped."""

    @property
    def due(self) -> date:
        """Rule 7: the last day to pay without a fine, three months after the loan was given."""

    def paid(self, today: date) -> int:
        """Return how much was paid back up to and including `today`."""

    def fines(self, today: date) -> int:
        """Rule 8: return 200 shillings for each month that has begun after the due date, up to `today`.

        On the due date itself it's 0, and the day after it's 200. The next month begins four months after
        the loan was given, and so on. After the day the loan was cleared, nothing is added any more.
        """

    def owed(self, today: date) -> int:
        """Return what was still to pay at the end of `today`. Before the loan was given, that's 0."""


class LoanBook:
    """All loans of the group."""

    def __init__(self, savings: dict[str, int]) -> None:
        """Start a book without loans. `savings` says how much each member has saved."""

    @property
    def loans(self) -> tuple[Loan, ...]:
        """All loans, the paid ones too, in the order they were given."""

    def lend(self, member: str, amount: int, today: date) -> Loan:
        """Write down a new loan and return it.

        Raises LoanRefused if the member isn't known or still has a loan, if the amount isn't a whole number
        above 0 or is more than three times the member's savings (rule 5), or if `today` is before the last
        day something was written in the book.
        """

    def repay(self, member: str, amount: int, today: date) -> int:
        """Write down a repayment and return what's still owed.

        Raises LoanRefused if the member has no open loan, if the amount isn't a whole number above 0 or is
        more than what's owed, or if `today` is before the last day something was written in the book.
        """

    def owed(self, member: str, today: date) -> int:
        """Return what `member` owes on `today`. That's 0 for somebody without a loan."""
