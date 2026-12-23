def match(pattern: str, path: str) -> dict[str, str] | None:
    """Compare a route's pattern with a path, piece by piece.

    Return the values that filled the pattern's {names}, or None when the path doesn't fit.
    match("/members/{number}", "/members/5") returns {"number": "5"}.
    """
