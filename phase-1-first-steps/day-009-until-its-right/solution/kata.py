# Ask for payments until somebody types done. Then print how many there were, and the total.
payments = 0
total = 0
while True:
    answer = input("Payment, or done: ")
    if answer == "done":
        break
    elif answer.isdigit():
        payments = payments + 1
        total = total + int(answer)
    else:
        print("I don't understand that.")
print(f"{payments} payments, KES {total:,}")
