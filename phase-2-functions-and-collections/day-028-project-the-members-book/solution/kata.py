def bar(amount, goal, width=20):
    """Return a bar of `width` characters, usually 20: # for the part that's reached, rounded down, - for the rest."""
    full = min(amount * width // goal, width)
    return "#" * full + "-" * (width - full)
