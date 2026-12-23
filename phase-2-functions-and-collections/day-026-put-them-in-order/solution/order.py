# A member is a dictionary: {"name": "Halima Yusuf", "phone": "0700000105", "savings": 4500}


def by_name(members):
    """Return a new list of the members from A to Z. Capitals and small letters count the same."""
    return sorted(members, key=lambda member: member["name"].lower())


def by_savings(members):
    """Return a new list of the members, the most savings first. When equal, by name from A to Z."""
    return sorted(members, key=lambda member: (-member["savings"], member["name"]))


def top(members, count):
    """Return a list with the names of the `count` members who have saved the most."""
    names = []
    for member in by_savings(members)[:count]:
        names.append(member["name"])
    return names
