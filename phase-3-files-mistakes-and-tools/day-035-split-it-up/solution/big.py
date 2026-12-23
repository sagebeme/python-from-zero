# Everything in one file. Leave this one as it is, and copy the pieces to their new places.
PHONES = {"Halima": "0700000105", "Kevin": "0700000104", "Njeri": "0700000103"}


def kes(amount):
    """Return the amount as people write it: 1500 gives "KES 1,500"."""
    return f"KES {amount:,}"


def share(total, people):
    """Return two amounts: what each person gets in whole shillings, and what's left over."""
    return total // people, total % people


def first_name(full_name):
    """Return the first word of a full name."""
    return full_name.split()[0]


def phone_of(full_name):
    """Return the member's phone number, or None if we don't have it."""
    return PHONES.get(first_name(full_name))


each, left = share(10000, 3)
for member in ["Halima Yusuf", "Kevin Mutua", "Njeri Kamau"]:
    print(f"{first_name(member)} ({phone_of(member)}) gets {kes(each)}")
print(f"Left in the box: {kes(left)}")
