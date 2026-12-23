# Ask for the savings, the amount, and whether they have a loan now (yes or no).
# Approved: at most three times the savings, and no other loan.
savings = int(input("How much have you saved? "))
amount = int(input("How much do you want to borrow? "))
has_loan = input("Do you have a loan now (yes or no)? ") == "yes"
enough_savings = amount <= savings * 3
if enough_savings and not has_loan:
    print("Loan approved.")
else:
    print("Loan refused.")
