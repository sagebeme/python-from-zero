class Rota:
    """Who cooks next. A Rota HAS a list, and can only do what's below."""

    def __init__(self, names):
        """Start with `names`, in this order. Changing that list later must not change the rota."""
        self._names = list(names)

    def next_cook(self):
        """Return the first name, and move it to the end."""
        name = self._names.pop(0)
        self._names.append(name)
        return name

    def swap(self, a, b):
        """Let the members `a` and `b` change places. Raises ValueError if one of them isn't in the rota."""
        first, second = self._names.index(a), self._names.index(b)
        self._names[first], self._names[second] = b, a
