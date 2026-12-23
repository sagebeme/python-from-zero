def tables(names, size):
    """Return a list of lists: the names in order, `size` at each table. The last table may have fewer."""
    result = []
    for start in range(0, len(names), size):
        result.append(names[start : start + size])
    return result
