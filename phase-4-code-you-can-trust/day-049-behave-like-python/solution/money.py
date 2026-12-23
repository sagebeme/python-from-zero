class Money:
    """An amount in whole shillings that can be shown, compared, sorted and added.

    shillings  the amount, a whole number
    """

    def __init__(self, shillings):
        self.shillings = shillings

    def __repr__(self):
        """Return how a programmer would write it: Money(1500)"""
        return f"Money({self.shillings})"

    def __str__(self):
        """Return how people read it: KES 1,500"""
        return f"KES {self.shillings:,}"

    def __eq__(self, other):
        """Return True if both are the same amount. Anything that isn't Money: return NotImplemented."""
        if not isinstance(other, Money):
            return NotImplemented
        return self.shillings == other.shillings

    def __lt__(self, other):
        """Return True if this is less than `other`. Anything that isn't Money: return NotImplemented."""
        if not isinstance(other, Money):
            return NotImplemented
        return self.shillings < other.shillings

    def __add__(self, other):
        """Return a new Money with both together. Anything that isn't Money: return NotImplemented."""
        if not isinstance(other, Money):
            return NotImplemented
        return Money(self.shillings + other.shillings)
