def full_years(start, today):
    """Return how many whole years have passed from the date `start` to the date `today`."""
    years = today.year - start.year
    if (today.month, today.day) < (start.month, start.day):
        years = years - 1
    return years
