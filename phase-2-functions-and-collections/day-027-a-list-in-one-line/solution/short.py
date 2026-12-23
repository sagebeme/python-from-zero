# A member is a dictionary: {"name": "Halima Yusuf", "phone": "0700000105", "savings": 4500}
# Write each of these with one comprehension.


def names_of(members):
    """Return a list of all names."""
    return [member["name"] for member in members]


def phones_below(members, amount):
    """Return a list of the phone numbers of the members who have saved less than `amount`."""
    return [member["phone"] for member in members if member["savings"] < amount]


def phone_book(members):
    """Return a dictionary: the key is the phone number, the value is the name."""
    return {member["phone"]: member["name"] for member in members}


def first_names(members):
    """Return the set of first names."""
    return {member["name"].split()[0] for member in members}
