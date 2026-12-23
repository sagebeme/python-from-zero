def cut(text: str, size: int, overlap: int) -> list[str]:
    """Cut a long text into pieces of `size` words. Each piece begins with the last `overlap` words of the one before.

    The last piece may be shorter, but it always holds at least one word that no earlier piece has.
    Raises ValueError unless 0 <= overlap < size.
    """
