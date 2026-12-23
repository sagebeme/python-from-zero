def match(pattern: str, path: str) -> dict[str, str] | None:
    """Compare a route's pattern with a path, piece by piece.

    Return the values that filled the pattern's {names}, or None when the path doesn't fit.
    match("/members/{number}", "/members/5") returns {"number": "5"}.
    """
    wanted, given = pattern.split("/"), path.split("/")
    if len(wanted) != len(given):
        return None
    found = {}
    for want, piece in zip(wanted, given, strict=True):
        if want.startswith("{") and want.endswith("}"):
            if not piece:
                return None
            found[want[1:-1]] = piece
        elif want != piece:
            return None
    return found
