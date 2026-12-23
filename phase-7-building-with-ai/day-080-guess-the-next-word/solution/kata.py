def can_say(model: dict[str, dict[str, int]], sentence: list[str]) -> bool:
    """Return True if `model` could write these words in this order: each one was seen right after the one before.

    `sentence` is a list of small-letter words. Every word must be known to the model, also when there's only one.
    An empty list gives False.
    """
    if not sentence or sentence[0] not in model:
        return False
    return all(following in model.get(word, {}) for word, following in zip(sentence, sentence[1:], strict=False))
