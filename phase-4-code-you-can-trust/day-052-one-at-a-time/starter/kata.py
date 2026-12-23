from collections.abc import Iterator
from datetime import date


def meeting_days(year: int, month: int) -> Iterator[date]:
    """Yield the second Saturday of every month, from the given month on. It never ends."""
