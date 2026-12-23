"""Day 52: One at a Time."""

import tracemalloc
from datetime import date
from itertools import count, islice

import pytest


def test_amounts(load):
    amounts = load("stream.py").amounts
    lines = ["Halima Yusuf;500\n", "\n", "Kevin Mutua;50\n", "   \n", "Musa Hassan;100"]
    assert list(amounts(lines)) == [500, 50, 100]
    assert list(amounts([])) == []


def test_amounts_takes_one_line_at_a_time(load):
    amounts = load("stream.py").amounts
    taken = []

    def lines():
        for n in range(1, 1000):
            taken.append(n)
            yield f"Halima Yusuf;{n}"

    stream = amounts(lines())
    assert next(stream) == 1
    assert next(stream) == 2
    assert len(taken) == 2, f"for the first two amounts, it took {len(taken)} lines. Use yield inside the loop"


def test_running_total(load):
    running_total = load("stream.py").running_total
    assert list(running_total([500, 100, 50])) == [500, 600, 650]
    assert list(running_total([])) == []
    assert list(islice(running_total(count(1)), 4)) == [1, 3, 6, 10], "it should work on numbers that never end"


def test_in_groups(load):
    in_groups = load("stream.py").in_groups
    names = ["Halima", "Kevin", "Njeri", "Musa", "Zawadi"]
    assert list(in_groups(names, 2)) == [["Halima", "Kevin"], ["Njeri", "Musa"], ["Zawadi"]]
    assert list(in_groups(names[:4], 2)) == [["Halima", "Kevin"], ["Njeri", "Musa"]], "no empty group at the end"
    assert list(in_groups(iter(names), 9)) == [names], "it should work with any iterable, not only with a list"
    assert list(in_groups([], 2)) == []


def test_total_in_file(load, work):
    total_in_file = load("stream.py").total_in_file
    (work / "small.txt").write_text("Halima Yusuf;500\n\nKevin Mutua;50\n", encoding="utf-8")
    assert total_in_file("small.txt") == 550


def test_a_big_file_needs_little_memory(load, work):
    total_in_file = load("stream.py").total_in_file
    (work / "big.txt").write_text("Halima Yusuf;500\n" * 100_000, encoding="utf-8")  # 1.7 million characters
    tracemalloc.start()
    try:
        assert total_in_file("big.txt") == 50_000_000
        peak = tracemalloc.get_traced_memory()[1]
    finally:
        tracemalloc.stop()
    assert peak < 1_000_000, "the whole file was in memory at once. Loop over the file itself"


def test_fix_me(run):
    assert run("fix_me.py").ok().lines == ["Total: 1100", "Payments: 3"]


@pytest.mark.parametrize(
    "start, days",
    [
        ((2026, 10), [date(2026, 10, 10), date(2026, 11, 14), date(2026, 12, 12), date(2027, 1, 9), date(2027, 2, 13)]),
        ((2027, 5), [date(2027, 5, 8), date(2027, 6, 12)]),
    ],
)
def test_kata_every_meeting_for_ever(load, start, days):
    meeting_days = load("kata.py").meeting_days
    assert list(islice(meeting_days(*start), len(days))) == days
