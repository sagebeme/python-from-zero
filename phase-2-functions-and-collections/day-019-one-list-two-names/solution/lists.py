def without(names, name):
    """Return a new list with the first `name` left out. `names` itself stays as it is."""
    fewer = names.copy()
    fewer.remove(name)
    return fewer


def add_all(names, new_names):
    """Put every one of `new_names` at the end of `names`. This changes `names`, and returns nothing."""
    for name in new_names:
        names.append(name)


def same_list(a, b):
    """Return True only when `a` and `b` are one and the same list."""
    return a is b
