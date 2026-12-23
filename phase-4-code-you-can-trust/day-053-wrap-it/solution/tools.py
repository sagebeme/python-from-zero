"""Tools that work on other functions."""

from collections.abc import Callable, Iterable, Iterator
from contextlib import contextmanager
from functools import wraps
from typing import Any

DIARY: list[str] = []  # logged() writes the names of the called functions in here


def total(members: Iterable[dict[str, int]], value: Callable[[dict[str, int]], int]) -> int:
    """Call `value` with each member, and return the sum of what comes back."""
    return sum(value(member) for member in members)


def logged(function: Callable[..., Any]) -> Callable[..., Any]:
    """A decorator: each time `function` is called, write its name in DIARY first.

    The function gets its arguments and returns its result as before, and keeps its name and docstring.
    """

    @wraps(function)
    def wrapper(*args: Any, **kwargs: Any) -> Any:
        DIARY.append(function.__name__)
        return function(*args, **kwargs)

    return wrapper


@contextmanager
def all_or_nothing(book: dict[str, int]) -> Iterator[None]:
    """For a `with` block that changes `book`. If the block ends in an error, `book` is as it was before.

    The error still goes on to the caller.
    """
    before = book.copy()
    try:
        yield
    except Exception:
        book.clear()
        book.update(before)
        raise
