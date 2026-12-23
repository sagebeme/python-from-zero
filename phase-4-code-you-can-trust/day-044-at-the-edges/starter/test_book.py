"""Your tests for book.py. Run them with: python course.py run 44 test_book.py"""

import pytest
from book import load_book, save_book


@pytest.fixture
def book():
    """A small book to test with. Each test that asks for `book` gets a new one."""
    return {"Halima Yusuf": 4000, "Kevin Mutua": 1500}


# Write your tests here. They may ask for `book` and `tmp_path` between their brackets.


if __name__ == "__main__":
    raise SystemExit(pytest.main([__file__, "-q"]))
