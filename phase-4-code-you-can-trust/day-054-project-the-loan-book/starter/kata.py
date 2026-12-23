def biggest_loan(savings: int, monthly: int) -> int:
    """Return the biggest loan in whole shillings that a member can get and pay back in time.

    It's at most three times `savings`. With its interest (10 percent, part of a shilling dropped), it must be
    paid back in three payments of at most `monthly` shillings. If no loan is possible, return 0.
    """
