from dataclasses import dataclass


@dataclass
class Item:
    """One line of the shopping list: a name, a price in shillings, and how many (1 if nobody says)."""

    name: str
    price: int
    count: int = 1

    def cost(self):
        """Return the price times how many."""
        return self.price * self.count


def bill(items):
    """Return the cost of all `items` together. An empty list costs 0."""
    return sum(item.cost() for item in items)
