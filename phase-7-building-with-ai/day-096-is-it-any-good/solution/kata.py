from math import comb


def chance_of_at_least(right: int, total: int, quality: float) -> float:
    """Return the chance of getting `right` or more of `total` questions right, by luck of the questions.

    `quality` is how often the assistant is right in the long run, from 0.0 to 1.0. The chance of exactly n right is
    comb(total, n) * quality**n * (1 - quality) ** (total - n). Add these up, from `right` to `total`.
    """
    return sum(comb(total, n) * quality**n * (1 - quality) ** (total - n) for n in range(right, total + 1))
