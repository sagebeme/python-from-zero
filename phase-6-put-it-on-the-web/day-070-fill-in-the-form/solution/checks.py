"""Is what somebody typed any good?"""

import re

MAX_NAME = 60


def find_mistakes(name: str, phone: str, taken: list[str]) -> dict[str, str]:
    """Check a new member's name and phone number. `taken` holds the phone numbers we already have.

    Return a message for each field with a mistake: {"name": "...", "phone": "..."}. Empty when all is well.
    """
    mistakes = {}
    if not name.strip():
        mistakes["name"] = "Please type a name."
    elif len(name.strip()) > MAX_NAME:
        mistakes["name"] = f"That name is too long: {MAX_NAME} letters at most."
    if not re.fullmatch(r"0[17][0-9]{8}", phone.strip()):
        mistakes["phone"] = "A phone number has 10 digits and starts with 07 or 01."
    elif phone.strip() in taken:
        mistakes["phone"] = "We already have a member with this number."
    return mistakes
