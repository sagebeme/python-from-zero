class Rota(list):
    """Who cooks next. It IS a list, so anybody can clear it, sort it or append to it. That's too much.

    Rebuild it: a Rota HAS a list, and can only do what's below.
    """

    def __init__(self, names):
        """Start with `names`, in this order. Changing that list later must not change the rota."""
        super().__init__(names)

    def next_cook(self):
        """Return the first name, and move it to the end."""
        name = self.pop(0)
        self.append(name)
        return name

    def swap(self, a, b):
        """Let the members `a` and `b` change places. Raises ValueError if one of them isn't in the rota."""
        first, second = self.index(a), self.index(b)
        self[first], self[second] = b, a
