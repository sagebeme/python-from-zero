"""Three sleepy tests: they pass whatever savers.py does. Wake them up.

Run them with: python course.py run 43 kata.py
"""

import pytest
from savers import biggest_saver


def test_the_biggest_saver_wins():
    biggest_saver({"Kevin": 1500, "Halima": 4000, "Musa": 2000})


def test_a_tie_goes_to_the_first():
    book = {"Halima": 4000, "Kevin": 4000}
    assert biggest_saver(book) == biggest_saver(book)


def test_an_empty_book():
    answer = biggest_saver({})
    assert answer == answer or "None"


if __name__ == "__main__":
    raise SystemExit(pytest.main([__file__, "-q"]))
