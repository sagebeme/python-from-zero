class Hall:
    """A hall with a fixed number of seats. The number of taken seats is never below 0 and never above that."""

    def __init__(self, seats):
        """Open a hall with `seats` seats, all of them free."""
        self._seats = seats
        self._taken = 0

    @property
    def free(self):
        """How many seats are still free."""
        return self._seats - self._taken

    def book(self, number):
        """Take `number` seats. Raises ValueError if it isn't more than 0, or if there aren't that many free."""
        if number <= 0 or number > self.free:
            raise ValueError(f"can't book {number} seats, {self.free} are free")
        self._taken += number

    def cancel(self, number):
        """Give `number` seats back. Raises ValueError if it isn't more than 0, or if fewer are taken."""
        if number <= 0 or number > self._taken:
            raise ValueError(f"can't give back {number} seats, {self._taken} are taken")
        self._taken -= number
