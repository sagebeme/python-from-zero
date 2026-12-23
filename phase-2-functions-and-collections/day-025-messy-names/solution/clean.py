def clean_name(text):
    """Return the name with single spaces, and a capital first letter for each part: "Halima Yusuf"."""
    parts = []
    for part in text.split():
        parts.append(part.capitalize())
    return " ".join(parts)


def clean_phone(text):
    """Return the phone number as ten digits, like "0700000105", or None if it isn't a good number.

    Spaces and - don't matter. It may start with 07, 01, 254 or +254.
    """
    number = text.replace(" ", "").replace("-", "")
    if number.startswith("+254"):
        number = "0" + number[4:]
    elif number.startswith("254"):
        number = "0" + number[3:]
    good_start = number.startswith("07") or number.startswith("01")
    if number.isdigit() and len(number) == 10 and good_start:
        return number
    return None


def read_member(line):
    """Return a member dictionary with name, phone and savings, or None if the phone number is bad.

    The line looks like this: "halima yusuf, 0700 000 105, 4500"
    """
    name, phone, savings = line.split(",")
    phone = clean_phone(phone)
    if phone is None:
        return None
    return {"name": clean_name(name), "phone": phone, "savings": int(savings)}
