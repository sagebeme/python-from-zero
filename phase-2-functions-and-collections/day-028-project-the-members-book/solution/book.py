# The members' book: a list of dictionaries like {"name": "Halima Yusuf", "phone": "0700000105", "savings": 4500}
# No print and no input in this file. That's the job of main.py.


def clean_name(text):
    """Return the name with single spaces, and a capital first letter for each part: "Halima Yusuf"."""
    return " ".join(part.capitalize() for part in text.split())


def clean_phone(text):
    """Return the phone number as ten digits, like "0700000105", or None if it isn't a good number."""
    number = text.replace(" ", "").replace("-", "")
    if number.startswith("+254"):
        number = "0" + number[4:]
    elif number.startswith("254"):
        number = "0" + number[3:]
    good_start = number.startswith("07") or number.startswith("01")
    if number.isdigit() and len(number) == 10 and good_start:
        return number
    return None


def find_member(members, phone):
    """Return the member with this phone number, however it was typed, or None if there's nobody."""
    number = clean_phone(phone)
    for member in members:
        if member["phone"] == number:
            return member
    return None


def add_member(members, name, phone):
    """Add a new member with savings 0 to `members`, and return the new member.

    Returns None and changes nothing if the name is empty, the phone number is bad or somebody has it already.
    """
    name = clean_name(name)
    number = clean_phone(phone)
    if name == "" or number is None or find_member(members, number) is not None:
        return None
    member = {"name": name, "phone": number, "savings": 0}
    members.append(member)
    return member


def pay(members, phone, amount):
    """Add `amount` to the savings of the member with this phone number, and return the member.

    Returns None and changes nothing if nobody has this number, or if the amount isn't more than 0.
    """
    member = find_member(members, phone)
    if member is None or amount <= 0:
        return None
    member["savings"] = member["savings"] + amount
    return member


def search(members, text):
    """Return a list of the members whose name contains `text`. Capitals and small letters count the same."""
    return [member for member in members if text.lower() in member["name"].lower()]


def ranking(members):
    """Return a new list of the members, the most savings first. When equal, by name from A to Z."""
    return sorted(members, key=lambda member: (-member["savings"], member["name"]))


def total_savings(members):
    """Return what all members have saved together."""
    return sum(member["savings"] for member in members)
