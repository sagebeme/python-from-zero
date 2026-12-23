"""Accounts of three kinds. Account is finished. The others are built from it."""


class Account:
    """Money in whole shillings. The balance is never less than 0."""

    def __init__(self, owner):
        self.owner = owner
        self._balance = 0

    @property
    def balance(self):
        """The shillings in the account."""
        return self._balance

    def deposit(self, amount):
        """Put `amount` shillings in. Raises ValueError if it isn't more than 0."""
        if amount <= 0:
            raise ValueError(f"the amount must be more than 0, not {amount}")
        self._balance += amount

    def withdraw(self, amount):
        """Take `amount` shillings out. Raises ValueError if it isn't more than 0, or more than there is."""
        if amount <= 0 or amount > self._balance:
            raise ValueError(f"can't take {amount} shillings from {self._balance}")
        self._balance -= amount

    def describe(self):
        """Return a line about the account, like "Halima Yusuf: KES 1,500"."""
        return f"{self.owner}: KES {self.balance:,}"


class GoalAccount(Account):
    """An account to save for something. Nothing can be taken out before the goal is reached.

    goal  the shillings to save. Once the balance has been that high, the money is free
    """

    def __init__(self, owner, goal):
        """Open an account like any other, and remember the goal."""
        super().__init__(owner)
        self.goal = goal
        self._reached = False

    def deposit(self, amount):
        """Put `amount` shillings in, as Account does, and see if the goal is reached."""
        super().deposit(amount)
        if self.balance >= self.goal:
            self._reached = True

    def withdraw(self, amount):
        """Take `amount` shillings out, as Account does. Raises ValueError as long as the goal wasn't reached."""
        if not self._reached:
            raise ValueError(f"the goal of {self.goal} shillings isn't reached yet")
        super().withdraw(amount)

    def describe(self):
        """Return the line that Account makes, and the goal: "Kevin Mutua: KES 800 (goal: KES 3,000)"."""
        return f"{super().describe()} (goal: KES {self.goal:,})"


class Treasury:
    """All of Umoja's money. It HAS two accounts: `savings` and `welfare`."""

    def __init__(self):
        """Open both accounts, for the owners "Umoja savings" and "Umoja welfare"."""
        self.savings = Account("Umoja savings")
        self.welfare = Account("Umoja welfare")

    def receive(self, amount):
        """Take a member's payment for one meeting: 100 shillings go to welfare, and the rest to savings.

        Raises ValueError if it's less than 600 shillings, and then nothing changes.
        """
        if amount < 600:
            raise ValueError(f"a member pays at least 600 shillings, not {amount}")
        self.welfare.deposit(100)
        self.savings.deposit(amount - 100)

    @property
    def total(self):
        """The shillings in both accounts together."""
        return self.savings.balance + self.welfare.balance
