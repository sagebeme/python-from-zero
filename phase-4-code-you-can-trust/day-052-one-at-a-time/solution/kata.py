from collections.abc import Iterator
from datetime import date, timedelta


def meeting_days(year: int, month: int) -> Iterator[date]:
    """Yield the second Saturday of every month, from the given month on. It never ends."""
    while True:
        day = date(year, month, 8)  # the second Saturday is always from the 8th to the 14th
        while day.weekday() != 5:
            day += timedelta(days=1)
        yield day
        month += 1
        if month == 13:
            year, month = year + 1, 1
