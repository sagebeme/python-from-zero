def in_words(errors: list[dict]) -> list[str]:
    """Turn the "detail" list of a 422 answer into one short sentence for each mistake.

    {"loc": ["body", "amount"], "msg": "Field required"} becomes "amount: Field required".
    When "loc" has more pieces after the first, join them with a dot. When it has none, start with "the whole form".
    """
