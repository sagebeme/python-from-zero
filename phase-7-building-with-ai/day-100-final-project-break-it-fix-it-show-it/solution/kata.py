from datetime import date


def certificate(name: str, first: date, last: date) -> str:
    """Return a certificate of three lines, between two lines of = signs as wide as the longest line:

        ==============================
        HALIMA
        finished 100 days of Python
        in 120 days, on 9 January 2027
        ==============================

    The name is in capitals. Both the first and the last day count. The months are written in English.
    """
    days = (last - first).days + 1
    lines = [
        name.upper(),
        "finished 100 days of Python",
        f"in {days} days, on {last.day} {last:%B} {last.year}",
    ]
    edge = "=" * max(len(line) for line in lines)
    return "\n".join([edge, *lines, edge])
