def change(before: int, now: int) -> str:
    """Return the change from one year to the next as whole percent: "+12%", "-3%", or "no change".

    "no change" is also the answer when it rounds to 0. When there was nothing before, return "new".
    """
    if before == 0:
        return "new" if now else "no change"
    percent = round((now - before) / before * 100)
    return f"{percent:+d}%" if percent else "no change"
