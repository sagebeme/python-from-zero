# Ask "How much? " until the answer is a whole number. After a wrong answer, print "Please type a number."
# Then print the amount, like: Thank you for KES 500
while True:
    try:
        amount = int(input("How much? "))
    except ValueError:
        print("Please type a number.")
    else:
        break
print(f"Thank you for KES {amount:,}")
