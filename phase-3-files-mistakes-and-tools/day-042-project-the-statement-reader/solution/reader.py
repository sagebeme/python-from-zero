"""Turn M-Pesa messages into payments."""

import re
from datetime import datetime


class BadMessage(Exception):
    """This text can't be used as a payment. The message says why."""


def read_message(text):
    """Return a payment: a dictionary with code, amount (an int), name, phone and when (a datetime).

    Raises BadMessage("not a payment message") if the text has another shape, and BadMessage("impossible date")
    if there's no such day or time.
    """
    match = re.fullmatch(
        r"(?P<code>[A-Z][A-Z0-9]{9}) Confirmed\. You have received Ksh(?P<amount>\d[\d,]*)\.00 "
        r"from (?P<name>.+) (?P<phone>0\d{9}) on (?P<when>\d{1,2}/\d{1,2}/\d\d at \d{1,2}:\d\d [AP]M)\. "
        r"New M-PESA balance is Ksh[\d,]+\.\d\d\.",
        text.strip(),
    )
    if match is None:
        raise BadMessage("not a payment message")
    try:
        when = datetime.strptime(match["when"], "%d/%m/%y at %I:%M %p")
    except ValueError as error:
        raise BadMessage("impossible date") from error
    return {
        "code": match["code"],
        "amount": int(match["amount"].replace(",", "")),
        "name": match["name"].title(),
        "phone": match["phone"],
        "when": when,
    }


def read_messages(lines):
    """Read many lines, and return three things: the payments, the rejected lines, and how many were repeats.

    Empty lines are skipped. Each rejected line is a dictionary with line (its number, from 1), reason and text.
    The same payment a second time is a repeat: it's counted, and otherwise ignored. A code that was used before with
    other details is rejected, with the reason "code used before with other details".
    """
    by_code = {}
    rejected = []
    repeats = 0
    for number, line in enumerate(lines, start=1):
        text = line.strip()
        if text == "":
            continue
        try:
            payment = read_message(text)
        except BadMessage as error:
            rejected.append({"line": number, "reason": str(error), "text": text})
            continue
        code = payment["code"]
        if code not in by_code:
            by_code[code] = payment
        elif by_code[code] == payment:
            repeats = repeats + 1
        else:
            rejected.append({"line": number, "reason": "code used before with other details", "text": text})
    return list(by_code.values()), rejected, repeats
