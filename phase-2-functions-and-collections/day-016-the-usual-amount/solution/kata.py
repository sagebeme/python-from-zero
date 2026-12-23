def dotted(left, right, width=30, fill="."):
    """Return left and right with `fill` in between, `width` characters long. Usually 30 characters and dots.

    There's always at least one `fill`, even if the line gets too long.
    """
    gap = width - len(left) - len(right)
    if gap < 1:
        gap = 1
    return left + fill * gap + right
