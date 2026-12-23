def by_last_name(names):
    """Return the full names sorted by their last word. When that's equal, the whole name decides."""
    return sorted(names, key=lambda name: (name.split()[-1], name))
