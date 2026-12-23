class Duration:
    """How long something took, in whole minutes."""

    def __init__(self, minutes):
        self.minutes = minutes

    def __str__(self):
        """Return hours and minutes, like 1:05."""
        return f"{self.minutes // 60}:{self.minutes % 60:02}"

    def __lt__(self, other):
        """Return True if this is shorter than `other`."""
        return self.minutes < other.minutes

    def __add__(self, other):
        """Return a new Duration as long as both together."""
        return Duration(self.minutes + other.minutes)
