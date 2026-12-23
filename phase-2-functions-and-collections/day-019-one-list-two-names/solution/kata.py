def next_week(rota):
    """Return next week's order: the first person goes to the end. `rota` itself stays as it is."""
    new = rota.copy()
    if new:
        first = new[0]
        new.remove(first)
        new.append(first)
    return new
