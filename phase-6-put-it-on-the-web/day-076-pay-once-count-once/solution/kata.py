from datetime import datetime, timedelta

PATIENCE = timedelta(minutes=10)


def forgotten(waiting: dict[str, datetime], now: datetime) -> list[str]:
    """Which requests have waited longer than PATIENCE for their callback? The one that waited longest comes first.

    `waiting` holds the time each question was sent, by CheckoutRequestID.
    """
    late = [checkout_id for checkout_id, sent in waiting.items() if now - sent > PATIENCE]
    return sorted(late, key=lambda checkout_id: waiting[checkout_id])
