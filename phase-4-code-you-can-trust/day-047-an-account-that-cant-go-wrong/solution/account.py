"""An account whose balance can never go below zero."""


class NotEnoughMoney(ValueError):
    """Somebody wants to take out more than there is."""


class Account:
    """A member's savings in whole shillings. Two things are always true:

    - the balance is never less than 0
    - the balance is the sum of the history
    """

    def __init__(self, owner):
        """Open an account for `owner`, with nothing in it."""
        self.owner = owner
        self._history = []

    @property
    def balance(self):
        """The shillings in the account. It can be read, but not set."""
        return sum(self._history)

    @property
    def history(self):
        """A tuple of all changes in order: plus for money in, minus for money out."""
        return tuple(self._history)

    def deposit(self, amount):
        """Put `amount` shillings in. Raises ValueError if it isn't more than 0."""
        if amount <= 0:
            raise ValueError(f"the amount must be more than 0, not {amount}")
        self._history.append(amount)

    def withdraw(self, amount):
        """Take `amount` shillings out.

        Raises ValueError if it isn't more than 0, and NotEnoughMoney if there's less than that in the account.
        """
        if amount <= 0:
            raise ValueError(f"the amount must be more than 0, not {amount}")
        if amount > self.balance:
            raise NotEnoughMoney(f"{self.owner} has {self.balance} shillings, not {amount}")
        self._history.append(-amount)


def transfer(source, target, amount):
    """Move `amount` shillings from the account `source` to the account `target`.

    If it's refused, the error goes on to the caller, and neither account has changed.
    """
    source.withdraw(amount)
    target.deposit(amount)
