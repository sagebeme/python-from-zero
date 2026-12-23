"""Your tests for book.py. Run them with: python course.py run 44 test_book.py"""

import pytest
from book import load_book, save_book


@pytest.fixture
def book():
    """A small book to test with. Each test that asks for `book` gets a new one."""
    return {"Halima Yusuf": 4000, "Kevin Mutua": 1500}


def test_what_was_saved_comes_back(book, tmp_path):
    save_book(tmp_path / "book.csv", book)
    assert load_book(tmp_path / "book.csv") == book


def test_saving_again_replaces_the_old_book(book, tmp_path):
    save_book(tmp_path / "book.csv", book)
    del book["Kevin Mutua"]
    save_book(tmp_path / "book.csv", book)
    assert load_book(tmp_path / "book.csv") == {"Halima Yusuf": 4000}


def test_no_file_yet(tmp_path):
    assert load_book(tmp_path / "nothing.csv") == {}


def test_a_name_with_a_comma(tmp_path):
    save_book(tmp_path / "book.csv", {"Hassan, Musa": 500})
    assert load_book(tmp_path / "book.csv") == {"Hassan, Musa": 500}


if __name__ == "__main__":
    raise SystemExit(pytest.main([__file__, "-q"]))
