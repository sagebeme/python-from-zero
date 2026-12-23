def better_and_worse(
    messages: list[str], right: list[str], first: list[str | None], second: list[str | None]
) -> tuple[list[str], list[str]]:
    """Compare the labels of two prompts. Return two lists of messages: what the second mended, and what it broke.

    Mended: `first` was wrong and `second` is right. Broken: the other way round. All four lists have the same order.
    """
    mended, broken = [], []
    for message, wanted, before, after in zip(messages, right, first, second, strict=True):
        if before != wanted and after == wanted:
            mended.append(message)
        if before == wanted and after != wanted:
            broken.append(message)
    return mended, broken
