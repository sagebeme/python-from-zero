def cut(text: str, size: int, overlap: int) -> list[str]:
    """Cut a long text into pieces of `size` words. Each piece begins with the last `overlap` words of the one before.

    The last piece may be shorter, but it always holds at least one word that no earlier piece has.
    Raises ValueError unless 0 <= overlap < size.
    """
    if not 0 <= overlap < size:
        raise ValueError("The overlap must be 0 or more, and smaller than the size.")
    words = text.split()
    pieces = []
    start = 0
    while start < len(words):
        pieces.append(" ".join(words[start : start + size]))
        if start + size >= len(words):
            break
        start += size - overlap
    return pieces
