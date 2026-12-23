from dataclasses import dataclass


class Item:
    """One line of the shopping list: a name, a price in shillings, and how many (1 if nobody says)."""

    def cost(self):
        """Return the price times how many."""


def bill(items):
    """Return the cost of all `items` together. An empty list costs 0."""
