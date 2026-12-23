class Money:
    """An amount in whole shillings that can be shown, compared, sorted and added.

    shillings  the amount, a whole number
    """

    def __init__(self, shillings):
        self.shillings = shillings

    def __repr__(self):
        """Return how a programmer would write it: Money(1500)"""

    def __str__(self):
        """Return how people read it: KES 1,500"""

    def __eq__(self, other):
        """Return True if both are the same amount. Anything that isn't Money: return NotImplemented."""

    def __lt__(self, other):
        """Return True if this is less than `other`. Anything that isn't Money: return NotImplemented."""

    def __add__(self, other):
        """Return a new Money with both together. Anything that isn't Money: return NotImplemented."""
