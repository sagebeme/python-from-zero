def edges(low, high):
    """Return the numbers worth testing for a rule that allows `low` to `high`, both included.

    They're each edge and its neighbours on both sides, from small to large, each number once:
    edges(1, 10) is [0, 1, 2, 9, 10, 11]. Raises ValueError if `low` is more than `high`.
    """
    if low > high:
        raise ValueError(f"low ({low}) is more than high ({high})")
    return sorted({low - 1, low, low + 1, high - 1, high, high + 1})
