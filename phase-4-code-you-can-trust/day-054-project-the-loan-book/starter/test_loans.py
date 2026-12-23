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


# Write at least one test for each line of the list above.


if __name__ == "__main__":
    raise SystemExit(pytest.main([__file__, "-q"]))
