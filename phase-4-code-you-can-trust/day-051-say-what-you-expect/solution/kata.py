def last_payment(payments: list[tuple[str, int]], name: str) -> int | None:
    """Return the last amount that `name` paid, or None if there's no payment by `name`.

    `payments` is a list of pairs, a name and shillings, the oldest first.
    """
    last = None
    for who, amount in payments:
        if who == name:
            last = amount
    return last
