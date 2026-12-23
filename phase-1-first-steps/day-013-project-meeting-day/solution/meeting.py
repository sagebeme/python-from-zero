# Meeting day at Umoja. Build it piece by piece, and run it after each one.

# 1. How many members came? A whole number from 0 to 12.
while True:
    answer = input("How many members came? ")
    if answer.isdigit() and int(answer) <= 12:
        break
    print("Please type a whole number from 0 to 12.")
came = int(answer)

# 2. For each of them: the name, paid (yes or no), late (yes or no).
#    A contribution is 500 shillings, and a late fine is 50.
contributions = 0
fines = 0
to_pay = ""
for number in range(1, came + 1):
    name = input(f"Name of member {number}: ")

    while True:
        paid = input(f"Has {name} paid the 500 (yes or no)? ").lower()
        if paid == "yes" or paid == "no":
            break
        print("Please type yes or no.")

    while True:
        late = input(f"Was {name} late (yes or no)? ").lower()
        if late == "yes" or late == "no":
            break
        print("Please type yes or no.")

    if paid == "yes":
        contributions += 500
    elif to_pay == "":
        to_pay = name
    else:
        to_pay = to_pay + ", " + name

    if late == "yes":
        fines += 50

# 3. How much cash is in the box?
while True:
    answer = input("How much cash is in the box? ")
    if answer.isdigit():
        break
    print("Please type a whole number.")
cash = int(answer)

# 4. The summary.
total = contributions + fines
if to_pay == "":
    to_pay = "nobody"
print("=" * 30)
print(f"Came:            {came:>4} of 12")
print(f"Contributions:   KES {contributions:>6,}")
print(f"Late fines:      KES {fines:>6,}")
print(f"Total:           KES {total:>6,}")
print(f"Cash in the box: KES {cash:>6,}")
print(f"Still to pay: {to_pay}")
if cash < total:
    print(f"KES {total - cash:,} is missing.")
elif cash > total:
    print(f"KES {cash - total:,} too much.")
else:
    print("The cash is right.")
