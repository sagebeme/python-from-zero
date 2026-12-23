"""Counting in months, which don't all have the same length."""

import calendar
from datetime import date


def add_months(day: date, months: int) -> date:
    """Return the same day of the month, `months` months later (0 or more).

    If that month is too short, it's its last day: 30 November plus 3 months is 28 February,
    or 29 February in a leap year.
    """
    count = day.month - 1 + months
    year, month = day.year + count // 12, count % 12 + 1
    last = calendar.monthrange(year, month)[1]
    return date(year, month, min(day.day, last))
