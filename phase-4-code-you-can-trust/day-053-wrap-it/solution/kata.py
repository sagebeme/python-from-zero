from collections.abc import Callable
from functools import wraps


def remember(function: Callable[[int], int]) -> Callable[[int], int]:
    """A decorator for a slow function with one number: work out each answer once, and remember it."""
    answers: dict[int, int] = {}

    @wraps(function)
    def wrapper(number: int) -> int:
        if number not in answers:
            answers[number] = function(number)
        return answers[number]

    return wrapper
