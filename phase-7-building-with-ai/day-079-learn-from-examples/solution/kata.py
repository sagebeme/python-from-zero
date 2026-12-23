from collections import Counter


def mix_ups(right: list[str], guessed: list[str]) -> list[tuple[str, str, int]]:
    """Return which labels get mixed up: (right label, guessed label, how often), the most frequent first.

    The two lists have the same length and order. Correct guesses are left out.
    Pairs that happen equally often are in alphabetical order.
    """
    wrong = Counter(pair for pair in zip(right, guessed, strict=True) if pair[0] != pair[1])
    rows = [(label, guess, times) for (label, guess), times in wrong.items()]
    return sorted(rows, key=lambda row: (-row[2], row[0], row[1]))
