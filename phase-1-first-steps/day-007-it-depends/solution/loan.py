# Ask for the savings, and then for the amount somebody wants to borrow.
# A member may borrow up to three times their own savings.
savings = int(input("How much have you saved? "))
amount = int(input("How much do you want to borrow? "))
most = savings * 3
if amount <= most:
    print(f"Yes. You can borrow KES {amount:,}.")
else:
    print(f"No. The most is KES {most:,}.")
