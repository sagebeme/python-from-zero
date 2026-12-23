"""Your tests for borrow.py. Run them with: python course.py run 44 test_borrow.py"""

import pytest
from borrow import may_borrow


@pytest.mark.parametrize(
    "amount, savings, allowed",
    [
        (1, 4000, True),
        (11999, 4000, True),
        (12000, 4000, True),
        (12001, 4000, False),
        (1, 0, False),
    ],
)
def test_three_times_the_savings(amount, savings, allowed):
    assert may_borrow(amount, savings) == allowed


@pytest.mark.parametrize("amount", [0, -1, -500])
def test_nothing_is_not_a_loan(amount):
    with pytest.raises(ValueError):
        may_borrow(amount, 4000)


if __name__ == "__main__":
    raise SystemExit(pytest.main([__file__, "-q"]))
