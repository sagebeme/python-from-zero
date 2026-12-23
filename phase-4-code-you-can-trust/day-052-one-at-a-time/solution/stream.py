"""Works through payments one at a time, however many there are."""

from collections.abc import Iterable, Iterator
from pathlib import Path


def amounts(lines: Iterable[str]) -> Iterator[int]:
    """Yield the amount from each line like "Halima Yusuf;500". Empty lines are skipped.

    It takes one line at a time, and never keeps them all.
    """
    for line in lines:
        if line.strip():
            yield int(line.split(";")[1])


def running_total(numbers: Iterable[int]) -> Iterator[int]:
    """Yield the sum so far after each number: 500, 100, 50 gives 500, 600, 650."""
    total = 0
    for number in numbers:
        total += number
        yield total


def in_groups(names: Iterable[str], size: int) -> Iterator[list[str]]:
    """Yield lists of `size` names, in order. The last list may be shorter, but never empty."""
    group = []
    for name in names:
        group.append(name)
        if len(group) == size:
            yield group
            group = []
    if group:
        yield group


def total_in_file(path: str | Path) -> int:
    """Return the sum of all amounts in the file `path`, without loading the whole file."""
    with open(path, encoding="utf-8") as file:
        return sum(amounts(file))
