def biggest_loan(savings: int, monthly: int) -> int:
    """Return the biggest loan in whole shillings that a member can get and pay back in time.

    It's at most three times `savings`. With its interest (10 percent, part of a shilling dropped), it must be
    paid back in three payments of at most `monthly` shillings. If no loan is possible, return 0.
    """
    best = 0
    for amount in range(1, 3 * savings + 1):
        if amount + amount * 10 // 100 <= 3 * monthly:
            best = amount
    return best
