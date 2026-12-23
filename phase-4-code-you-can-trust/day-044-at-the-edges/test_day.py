"""Day 44: At the Edges.

Your tests are tested too: they run against the right code, and then against code with a mistake put in on purpose.
"""


import pytest


def test_your_tests_of_the_limit(check_their_tests):
    check_their_tests("test_borrow.py", "borrow.py", {
        "exactly three times the savings is refused": ("amount <= 3 * savings", "amount < 3 * savings"),
        "one shilling more than the limit is allowed": ("amount <= 3 * savings", "amount <= 3 * savings + 1"),
        "a loan of 0 shillings is allowed": ("if amount <= 0", "if amount < 0"),
        "a loan of less than 0 shillings is allowed": ("if amount <= 0", "if amount == 0"),
        "a loan of 0 shillings gives False, not a ValueError": (
            'raise ValueError(f"a loan must be more than 0 shillings, not {amount}")', "return False",
        ),
    })  # fmt: skip


def test_your_tests_of_the_book(check_their_tests):
    check_their_tests("test_book.py", "book.py", {
        "the amounts come back as text": ("int(amount)", "amount"),
        "saving again adds to the old file instead of replacing it": ('open(path, "w"', 'open(path, "a"'),
        "a file that isn't there crashes the program": ("if not Path(path).exists()", "if False"),
        "only the last member comes back": ("book[name] = int(amount)", "book = {name: int(amount)}"),
    })  # fmt: skip


def test_kata_edges(load):
    edges = load("kata.py").edges
    assert edges(1, 10) == [0, 1, 2, 9, 10, 11]
    assert edges(1, 2) == [0, 1, 2, 3], "each number only once"
    assert edges(5, 5) == [4, 5, 6]
    assert edges(-3, 0) == [-4, -3, -2, -1, 0, 1]
    with pytest.raises(ValueError):
        edges(10, 1)
