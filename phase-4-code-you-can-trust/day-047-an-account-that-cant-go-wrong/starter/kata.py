class Hall:
    """A hall with a fixed number of seats. The number of taken seats is never below 0 and never above that."""

    def __init__(self, seats):
        """Open a hall with `seats` seats, all of them free."""

    # `free` should be readable without brackets: hall.free
    def free(self):
        """How many seats are still free."""

    def book(self, number):
        """Take `number` seats. Raises ValueError if it isn't more than 0, or if there aren't that many free."""

    def cancel(self, number):
        """Give `number` seats back. Raises ValueError if it isn't more than 0, or if fewer are taken."""
