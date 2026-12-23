def busiest_day(payments):
    """Return the date on which the most money came in, or None if there are no payments.

    If two days are equal, return the earlier one. Each payment has "when" (a datetime) and "amount".
    """
    per_day = {}
    for payment in payments:
        day = payment["when"].date()
        per_day[day] = per_day.get(day, 0) + payment["amount"]
    if not per_day:
        return None
    return max(sorted(per_day), key=per_day.get)
