def fit(width: int, height: int, longest: int = 1000) -> tuple[int, int]:
    """Return the new width and height of a picture, so that its longer side is at most `longest`.

    The shape stays the same: both sides shrink by the same share. Whole numbers, rounded down, and never under 1.
    A picture that's small enough stays as it is.
    """
    biggest = max(width, height)
    if biggest <= longest:
        return width, height
    return max(1, width * longest // biggest), max(1, height * longest // biggest)
