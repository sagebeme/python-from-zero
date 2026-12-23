def short_name(name):
    """Return the name the way it goes on the wall list. test_kata.py says how, by example."""
    words = name.split()
    if len(words) < 2:
        return "".join(words)
    return f"{words[0]} {words[-1][0].upper()}."
