"""Keeping people's details out of the log."""


def mask_phone(phone: str) -> str:
    """Hide a phone number, except its last three digits: "0700000105" becomes "*******105".

    Somebody can type anything in that box, also a password. So text that isn't 10 digits becomes "(not a number)".
    """
    if len(phone) != 10 or not (phone.isascii() and phone.isdigit()):
        return "(not a number)"
    return "*******" + phone[-3:]
