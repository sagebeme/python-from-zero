def most_and_least(payments):
    """Return two names: who paid the most and who paid the least. When equal, the first in the list counts."""
    most_name, most = payments[0]
    least_name, least = payments[0]
    for name, amount in payments:
        if amount > most:
            most_name, most = name, amount
        if amount < least:
            least_name, least = name, amount
    return most_name, least_name
