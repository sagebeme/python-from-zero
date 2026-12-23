class WelfareFund:
    """The money for members who lose somebody close (rule 9).

    balance  the shillings in the fund, 0 at the start
    helped   a list of the names of members who got help, empty at the start
    """

    def __init__(self):
        """Set up an empty fund."""
        self.balance = 0
        self.helped = []

    def collect(self, members):
        """Add 100 shillings for each of `members`, a number."""
        self.balance += 100 * members

    def help(self, name):
        """Give 5,000 shillings to `name`.

        If there's enough money, take it out, remember the name in `helped`, and return True.
        If there isn't, change nothing and return False.
        """
        if self.balance < 5000:
            return False
        self.balance -= 5000
        self.helped.append(name)
        return True
