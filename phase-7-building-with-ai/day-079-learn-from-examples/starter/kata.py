from collections import Counter


def mix_ups(right: list[str], guessed: list[str]) -> list[tuple[str, str, int]]:
    """Return which labels get mixed up: (right label, guessed label, how often), the most frequent first.

    The two lists have the same length and order. Correct guesses are left out.
    Pairs that happen equally often are in alphabetical order.
    """
