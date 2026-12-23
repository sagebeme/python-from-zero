def in_circles(calls: list[str], times: int = 3) -> bool:
    """Return True if the last `times` calls are all the same.

    Each call is a text like 'get_savings {"member": "Kevin Mutua"}'. With fewer than `times` calls, return False.
    """
    last = calls[-times:]
    return len(last) == times and len(set(last)) == 1
