"""The parts that need no AI: hiding phone numbers, and the messages that a plain rule can sort."""

import re

# 0700000105, 0700 000 105, 0700-000-105, 254700000105 or +254 700 000 105
PHONE = r"(?<![\w+])(?:\+?254|0)[ -]?[17]\d{2}(?:[ -]?\d{3}){2}(?!\d)"

# A message with one of these texts in it gets that label. Only texts that leave no doubt belong here.
SURE = {
    "loan": ("can i borrow", "could i borrow", "i want to borrow", "i need a loan"),
    "payment": ("confirmed. you have received ksh",),
    "absence": ("i can't come", "i cannot come", "i won't come", "i will miss the meeting"),
}


def hide_phones(text: str) -> str:
    """Return `text` with every Kenyan mobile number replaced by [phone]."""
    return re.sub(PHONE, "[phone]", text)


def by_rule(text: str) -> str | None:
    """Return the label from SURE whose texts are in `text`, or None.

    Capitals don't matter, and neither does the curly apostrophe (’) that phones write.
    If texts of two different labels are in it, that's a doubt, so the answer is None too.
    """
    small = text.lower().replace("’", "'")
    found = [label for label, sure in SURE.items() if any(piece in small for piece in sure)]
    return found[0] if len(found) == 1 else None
