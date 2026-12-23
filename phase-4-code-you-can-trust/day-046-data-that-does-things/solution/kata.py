class FoodQueue:
    """The people waiting for food, in the order they came."""

    def __init__(self):
        """Set up a queue with nobody in it."""
        self.names = []

    def join(self, name):
        """Put `name` at the end of the queue."""
        self.names.append(name)

    def serve(self):
        """Take the first person out of the queue and return the name. Return None if nobody is waiting."""
        if not self.names:
            return None
        return self.names.pop(0)

    def waiting(self):
        """Return how many people are waiting."""
        return len(self.names)
