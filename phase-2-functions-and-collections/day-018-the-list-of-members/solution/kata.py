def longest(names):
    """Return the longest name, the first of them if several are equally long, or "" for an empty list."""
    best = ""
    for name in names:
        if len(name) > len(best):
            best = name
    return best
