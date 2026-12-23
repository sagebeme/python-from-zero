class Member:
    """One member of Umoja, with what they've paid.

    name      the full name, like "Halima Yusuf"
    phone     the phone number, as text
    payments  a list of the amounts paid so far, empty at the start
    """

    def __init__(self, name, phone):
        """Set up a new member. This runs when somebody writes Member("Halima Yusuf", "0700000105")."""

    def pay(self, amount):
        """Remember a payment of `amount` shillings. Raises ValueError if it isn't more than 0."""

    def total(self):
        """Return the sum of all payments."""

    def first_name(self):
        """Return only the first name, like "Halima"."""
