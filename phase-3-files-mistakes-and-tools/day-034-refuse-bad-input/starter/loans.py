class ChamaError(Exception):
    """Something the rules of the chama don't allow. The message can be shown to a member."""


# Make two more here, in the same way. Both are kinds of ChamaError: UnknownMember and LoanRefused.


def check_amount(amount):
    """Do nothing if `amount` is 1 or more. Raise ChamaError, with the amount in the message, if it's less."""


def borrow(savings, loans, name, amount):
    """Give `name` a loan: write what they owe in `loans`, and return it. That's the amount and 10 percent interest.

    savings: a dictionary, name to savings. loans: a dictionary, name to what's owed. A paid loan isn't in it.
    Raises UnknownMember if the name isn't in `savings`, ChamaError if the amount is less than 1, and LoanRefused
    if there's already a loan, or if the amount is more than three times the savings. Then `loans` stays as it is.
    """


def answer(savings, loans, name, amount):
    """Try to give the loan, and return a sentence: "Halima owes KES 9,900", or "Sorry: " and the error's message."""
