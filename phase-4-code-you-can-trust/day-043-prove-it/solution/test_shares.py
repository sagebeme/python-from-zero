"""Your tests for shares.py. Run them with: python course.py run 43 test_shares.py"""

import pytest
from shares import split_evenly


def test_no_shilling_is_lost():
    assert sum(split_evenly(1000, 3)) == 1000


def test_the_first_members_get_one_more():
    assert split_evenly(1001, 3) == [334, 334, 333]


def test_an_even_split():
    assert split_evenly(900, 3) == [300, 300, 300]


if __name__ == "__main__":
    raise SystemExit(pytest.main([__file__, "-q"]))
