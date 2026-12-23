from itertools import combinations


def cooking_pairs(names):
    """Return a list with every pair of two different people. Each pair comes once, in the order of `names`."""
    return list(combinations(names, 2))
