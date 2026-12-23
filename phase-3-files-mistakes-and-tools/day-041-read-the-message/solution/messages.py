import re
from datetime import datetime


def read_message(text):
    """Return the parts of an M-Pesa message about money received, or None if the text isn't one.

    A dictionary with code, amount (an int), name ("Halima Yusuf"), phone, and when (a datetime).
    An amount with cents, like Ksh500.50, isn't accepted: we count in whole shillings.
    Raises ValueError if the message has the right shape, but an impossible date such as 31/02/27.
    """
    match = re.fullmatch(
        r"(?P<code>[A-Z][A-Z0-9]{9}) Confirmed\. You have received Ksh(?P<amount>\d[\d,]*)\.00 "
        r"from (?P<name>.+) (?P<phone>0\d{9}) on (?P<when>\d{1,2}/\d{1,2}/\d\d at \d{1,2}:\d\d [AP]M)\. "
        r"New M-PESA balance is Ksh[\d,]+\.\d\d\.",
        text.strip(),
    )
    if match is None:
        return None
    return {
        "code": match["code"],
        "amount": int(match["amount"].replace(",", "")),
        "name": match["name"].title(),
        "phone": match["phone"],
        "when": datetime.strptime(match["when"], "%d/%m/%y at %I:%M %p"),
    }


def find_codes(text):
    """Return a list of all M-Pesa codes in the text: words of 10 capitals and digits that start with a capital."""
    return re.findall(r"\b[A-Z][A-Z0-9]{9}\b", text)


def hide_phones(text):
    """Return the text with the middle of every phone number hidden: 0700000105 becomes 0700***105."""
    return re.sub(r"\b(0\d{3})\d{3}(\d{3})\b", r"\1***\2", text)
