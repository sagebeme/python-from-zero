# A member is a dictionary: {"name": "Halima Yusuf", "phone": "0700000105", "savings": 4500}


def find(members, phone):
    """Return the member with this phone number, or None if there's nobody."""
    for member in members:
        if member["phone"] == phone:
            return member
    return None


def total_savings(members):
    """Return what all members have saved together."""
    total = 0
    for member in members:
        total = total + member["savings"]
    return total


def below(members, amount):
    """Return a list with the names of the members who have saved less than `amount`."""
    names = []
    for member in members:
        if member["savings"] < amount:
            names.append(member["name"])
    return names


def group_by_month(payments):
    """Return a dictionary: for each month, a list of the names of those who paid.

    A payment is a dictionary: {"name": "Halima", "month": "October", "amount": 500}
    """
    by_month = {}
    for payment in payments:
        month = payment["month"]
        if month not in by_month:
            by_month[month] = []
        by_month[month].append(payment["name"])
    return by_month
