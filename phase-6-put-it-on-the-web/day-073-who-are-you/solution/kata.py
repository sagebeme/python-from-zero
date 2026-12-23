from datetime import datetime, timedelta

MOST = 5
WAIT = timedelta(minutes=15)


def must_wait(wrong: list[datetime], now: datetime) -> bool:
    """Must this phone number wait before it tries again at `now`? `wrong` holds its wrong tries, in any order.

    True when there were MOST or more in the last WAIT. A try exactly WAIT ago no longer counts.
    """
    return len([when for when in wrong if now - when < WAIT]) >= MOST
