# Ask how much somebody wants to borrow.
# Print the interest (10 percent), what they pay back, and what that is each month for three months.
amount = int(input("How much do you want to borrow? "))
interest = amount * 10 // 100
total = amount + interest
print(f"Interest: KES {interest:,}")
print(f"To pay back: KES {total:,}")
print(f"Each month: KES {total // 3:,}")
print(f"Left over for the last month: KES {total % 3:,}")
