def late_fine(month):
    """Return the fine for a loan that is in its `month`th month: nothing up to 3, then 200 for each month."""
    if month <= 3:
        return 0
    return (month - 3) * 200
