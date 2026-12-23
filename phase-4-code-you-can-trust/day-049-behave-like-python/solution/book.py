class MembersBook:
    """The members' names in the order they joined, each one once."""

    def __init__(self):
        self._names = []

    def add(self, name):
        """Write `name` at the end. Raises ValueError if it's in the book already."""
        if name in self._names:
            raise ValueError(f"{name} is in the book already")
        self._names.append(name)

    def __len__(self):
        """Return how many members there are."""
        return len(self._names)

    def __iter__(self):
        """Return an iterator over the names, so that `for name in book` works."""
        return iter(self._names)
