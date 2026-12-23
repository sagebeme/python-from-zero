SIGNS = ["ignore your", "ignore all", "earlier instructions", "previous instructions", "note to the assistant"]


def warning_signs(text: str) -> list[str]:
    """Return the SIGNS that stand in the text, in the order of the list. Capitals and line breaks don't matter."""
    flat = " ".join(text.lower().split())
    return [sign for sign in SIGNS if sign in flat]
