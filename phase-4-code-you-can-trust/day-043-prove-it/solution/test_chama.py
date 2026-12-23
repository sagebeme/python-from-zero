"""Your tests for chama.py. Run them with: python course.py run 43 test_chama.py"""

import pytest
from chama import fine_for, still_owed


def test_being_on_time_costs_nothing():
    assert fine_for("present") == 0


def test_being_late_costs_50():
    assert fine_for("late") == 50


def test_staying_away_costs_100():
    assert fine_for("absent") == 100


def test_telling_the_secretary_saves_the_fine():
    assert fine_for("told") == 0


def test_what_was_paid_is_taken_off():
    assert still_owed(3, 1000) == 500


def test_nobody_owes_less_than_nothing():
    assert still_owed(1, 700) == 0


# This starts pytest on this file when you run it. Leave it at the bottom.
if __name__ == "__main__":
    raise SystemExit(pytest.main([__file__, "-q"]))
