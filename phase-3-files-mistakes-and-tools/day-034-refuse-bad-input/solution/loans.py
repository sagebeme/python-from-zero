class ChamaError(Exception):
    """Something the rules of the chama don't allow. The message can be shown to a member."""


class UnknownMember(ChamaError):
    """There's no member with that name."""


class LoanRefused(ChamaError):
    """The rules don't allow this loan."""


def check_amount(amount):
    """Do nothing if `amount` is 1 or more. Raise ChamaError, with the amount in the message, if it's less."""
    if amount < 1:
        raise ChamaError(f"An amount must be at least 1, not {amount}")


def borrow(savings, loans, name, amount):
    """Give `name` a loan: write what they owe in `loans`, and return it. That's the amount and 10 percent interest.

    savings: a dictionary, name to savings. loans: a dictionary, name to what's owed. A paid loan isn't in it.
    Raises UnknownMember if the name isn't in `savings`, ChamaError if the amount is less than 1, and LoanRefused
    if there's already a loan, or if the amount is more than three times the savings. Then `loans` stays as it is.
    """
    if name not in savings:
        raise UnknownMember(f"{name} is not a member")
    check_amount(amount)
    if name in loans:
        raise LoanRefused(f"{name} still owes KES {loans[name]:,}")
    limit = savings[name] * 3
    if amount > limit:
        raise LoanRefused(f"{name} can borrow up to KES {limit:,}")
    owed = amount + amount * 10 // 100
    loans[name] = owed
    return owed


def answer(savings, loans, name, amount):
    """Try to give the loan, and return a sentence: "Halima owes KES 9,900", or "Sorry: " and the error's message."""
    try:
        owed = borrow(savings, loans, name, amount)
    except ChamaError as error:
        return f"Sorry: {error}"
    return f"{name} owes KES {owed:,}"
