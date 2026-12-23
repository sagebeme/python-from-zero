"""Three tests that were sleepy, and are now awake.

Run them with: python course.py run 43 kata.py
"""

import pytest
from savers import biggest_saver


def test_the_biggest_saver_wins():
    assert biggest_saver({"Kevin": 1500, "Halima": 4000, "Musa": 2000}) == "Halima"


def test_a_tie_goes_to_the_first():
    book = {"Halima": 4000, "Kevin": 4000}
    assert biggest_saver(book) == "Halima"


def test_an_empty_book():
    assert biggest_saver({}) is None


if __name__ == "__main__":
    raise SystemExit(pytest.main([__file__, "-q"]))
