# Ask how much cash is in the box, until the answer is a whole number.
# Then print: Cash: KES 1,050
while True:
    answer = input("How much cash is in the box? ")
    if answer.isdigit():
        break
    print("Please type a whole number.")
cash = int(answer)
print(f"Cash: KES {cash:,}")
