"""Everything about money."""


def kes(amount):
    """Return the amount as people write it: 1500 gives "KES 1,500"."""
    return f"KES {amount:,}"


def share(total, people):
    """Return two amounts: what each person gets in whole shillings, and what's left over."""
    return total // people, total % people
