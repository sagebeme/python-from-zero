def columns(members):
    """Return the table by columns: a dictionary with a list of names, a list of phones and a list of savings."""
    table = {"name": [], "phone": [], "savings": []}
    for member in members:
        for key, value in member.items():
            table[key].append(value)
    return table
