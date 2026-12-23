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
        return self.amount * 10 // 100

    @property
    def due(self) -> date:
        """Rule 7: the last day to pay without a fine, three months after the loan was given."""
        return add_months(self.given, 3)

    def paid(self, today: date) -> int:
        """Return how much was paid back up to and including `today`."""
        return sum(amount for day, amount in self.payments if day <= today)

    def fines(self, today: date) -> int:
        """Rule 8: return 200 shillings for each month that has begun after the due date, up to `today`.

        On the due date itself it's 0, and the day after it's 200. The next month begins four months after
        the loan was given, and so on. After the day the loan was cleared, nothing is added any more.
        """
        if self.cleared is not None and self.cleared < today:
            today = self.cleared
        late = 0
        while today > add_months(self.given, 3 + late):
            late += 1
        return 200 * late

    def owed(self, today: date) -> int:
        """Return what was still to pay at the end of `today`. Before the loan was given, that's 0."""
        if today < self.given:
            return 0
        return self.amount + self.interest + self.fines(today) - self.paid(today)


class LoanBook:
    """All loans of the group."""

    def __init__(self, savings: dict[str, int]) -> None:
        """Start a book without loans. `savings` says how much each member has saved."""
        self._savings = savings.copy()
        self._loans: list[Loan] = []
        self._last_day = date.min  # the earliest date there is, so any first day is fine

    @property
    def loans(self) -> tuple[Loan, ...]:
        """All loans, the paid ones too, in the order they were given."""
        return tuple(self._loans)

    def lend(self, member: str, amount: int, today: date) -> Loan:
        """Write down a new loan and return it.

        Raises LoanRefused if the member isn't known or still has a loan, if the amount isn't a whole number
        above 0 or is more than three times the member's savings (rule 5), or if `today` is before the last
        day something was written in the book.
        """
        self._check(amount, today)
        if member not in self._savings:
            raise LoanRefused(f"{member} isn't a member")
        if self._open_loan(member) is not None:
            raise LoanRefused(f"{member} still has a loan")
        limit = 3 * self._savings[member]
        if amount > limit:
            raise LoanRefused(f"{member} can borrow up to {limit} shillings, not {amount}")
        loan = Loan(member, amount, today)
        self._loans.append(loan)
        self._last_day = today
        return loan

    def repay(self, member: str, amount: int, today: date) -> int:
        """Write down a repayment and return what's still owed.

        Raises LoanRefused if the member has no open loan, if the amount isn't a whole number above 0 or is
        more than what's owed, or if `today` is before the last day something was written in the book.
        """
        self._check(amount, today)
        loan = self._open_loan(member)
        if loan is None:
            raise LoanRefused(f"{member} has no loan to repay")
        owed = loan.owed(today)
        if amount > owed:
            raise LoanRefused(f"{member} owes {owed} shillings, not {amount}")
        loan.payments.append((today, amount))
        self._last_day = today
        if amount == owed:
            loan.cleared = today
        return owed - amount

    def owed(self, member: str, today: date) -> int:
        """Return what `member` owes on `today`. That's 0 for somebody without a loan."""
        return sum(loan.owed(today) for loan in self._loans if loan.member == member)

    def _open_loan(self, member: str) -> Loan | None:
        """Return the loan that `member` hasn't paid back yet, or None."""
        for loan in self._loans:
            if loan.member == member and loan.cleared is None:
                return loan
        return None

    def _check(self, amount: int, today: date) -> None:
        """Raise LoanRefused if `amount` isn't a whole number above 0, or `today` is too early."""
        if not isinstance(amount, int) or amount <= 0:
            raise LoanRefused(f"the amount must be a whole number above 0, not {amount}")
        if today < self._last_day:
            raise LoanRefused(f"the book is written up to {self._last_day}, so {today} is too early")
