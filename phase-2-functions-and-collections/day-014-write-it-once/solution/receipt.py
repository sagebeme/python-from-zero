def welcome():
    """Print the welcome for the start of a meeting."""
    print("Karibu Umoja!")
    print("The meeting starts at 2 pm.")


def receipt(name, amount):
    """Print a receipt of four lines: RECEIPT, the name, the amount paid, and Asante!"""
    print("RECEIPT")
    print(f"Name: {name}")
    print(f"Paid: KES {amount:,}")
    print("Asante!")


# Try your functions down here, below all of them. For example: receipt("Halima", 1500)
receipt("Halima", 1500)
receipt("Kevin", 500)
