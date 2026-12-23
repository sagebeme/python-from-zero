from difflib import get_close_matches


def did_you_mean(name, known):
    """Return the known package that `name` looks like. Return None if it's exactly right, or like none of them."""
