def column_name(number: int) -> str:
    """Return the letters of an Excel column: 1 is A, 26 is Z, 27 is AA, 28 is AB."""
    letters = ""
    while number > 0:
        number, rest = divmod(number - 1, 26)
        letters = chr(ord("A") + rest) + letters
    return letters
