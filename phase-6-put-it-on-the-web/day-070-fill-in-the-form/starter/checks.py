"""Is what somebody typed any good?"""

import re

MAX_NAME = 60


def find_mistakes(name: str, phone: str, taken: list[str]) -> dict[str, str]:
    """Check a new member's name and phone number. `taken` holds the phone numbers we already have.

    Return a message for each field with a mistake: {"name": "...", "phone": "..."}. Empty when all is well.
    """
    # The messages:
    #   "Please type a name."                                      nothing, or only spaces
    #   "That name is too long: 60 letters at most."
    #   "A phone number has 10 digits and starts with 07 or 01."
    #   "We already have a member with this number."
