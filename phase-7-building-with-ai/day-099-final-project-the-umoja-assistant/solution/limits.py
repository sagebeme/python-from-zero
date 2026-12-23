"""A limit on what one member may use. Ready-made."""


class Budget:
    """Counts tokens (Day 84): what a paid service charges for, and what a slow laptop has to work through."""

    def __init__(self, most: int = 20_000):
        self.most = most
        self.used = 0

    def add(self, tokens: int) -> None:
        """Count tokens that were used."""
        self.used += tokens

    @property
    def empty(self) -> bool:
        """True when nothing is left."""
        return self.used >= self.most
