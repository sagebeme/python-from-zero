from difflib import get_close_matches


def did_you_mean(name, known):
    """Return the known package that `name` looks like. Return None if it's exactly right, or like none of them."""
    if name in known:
        return None
    close = get_close_matches(name, known, n=1, cutoff=0.8)
    if close:
        return close[0]
    return None
