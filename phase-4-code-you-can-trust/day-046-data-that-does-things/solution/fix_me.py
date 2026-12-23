# Every table at the party has its own list of guests. It prints: Table 1: ['Halima'] and then Table 2: ['Kevin']


class Table:
    """One table at the party, with its guests."""

    def __init__(self, number):
        self.number = number
        self.guests = []

    def seat(self, name):
        """Put a guest at this table."""
        self.guests.append(name)


first = Table(1)
second = Table(2)
first.seat("Halima")
second.seat("Kevin")
print(f"Table {first.number}: {first.guests}")
print(f"Table {second.number}: {second.guests}")
