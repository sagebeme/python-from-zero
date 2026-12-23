"""Your tests for votes.py, written before the code. Run them with: python course.py run 45 test_votes.py"""

import pytest
from votes import decide


def test_everybody_agrees():
    assert decide(12, 12, 12) == "passed"


def test_two_thirds_must_be_there():
    assert decide(12, 7, 7) == "too few present"
    assert decide(12, 8, 8) == "passed"


def test_two_thirds_when_it_does_not_divide_evenly():
    assert decide(11, 7, 7) == "too few present"
    assert decide(11, 8, 8) == "passed"


def test_half_is_not_more_than_half():
    assert decide(12, 10, 5) == "not passed"
    assert decide(12, 10, 6) == "passed"
    assert decide(12, 9, 5) == "passed"


@pytest.mark.parametrize("members, present, agree", [(12, 9, 10), (12, 13, 8), (12, 10, -1)])
def test_impossible_numbers_are_refused(members, present, agree):
    with pytest.raises(ValueError):
        decide(members, present, agree)


if __name__ == "__main__":
    raise SystemExit(pytest.main([__file__, "-q"]))
