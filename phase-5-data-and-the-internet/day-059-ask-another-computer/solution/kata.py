from typing import Any


def dry_days(answer: dict[str, Any], limit: float = 1.0) -> list[str]:
    """Return the dates with less than `limit` millimetres of rain, from a weather API's answer.

    A day whose rain is None isn't known, so it's left out.
    """
    daily = answer["daily"]
    days = zip(daily["time"], daily["precipitation_sum"], strict=True)
    return [day for day, rain in days if rain is not None and rain < limit]
