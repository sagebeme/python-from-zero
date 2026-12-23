def clean_name(text):
    """Return the name with single spaces, and a capital first letter for each part: "Halima Yusuf"."""


def clean_phone(text):
    """Return the phone number as ten digits, like "0700000105", or None if it isn't a good number.

    Spaces and - don't matter. It may start with 07, 01, 254 or +254.
    """


def read_member(line):
    """Return a member dictionary with name, phone and savings, or None if the phone number is bad.

    The line looks like this: "halima yusuf, 0700 000 105, 4500"
    """
