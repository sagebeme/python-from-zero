# Ask how many payments there are, then ask for each one. Print the total at the end.
count = int(input("How many payments? "))
total = 0
for number in range(1, count + 1):
    total += int(input(f"Payment {number}: "))
print(f"Total: KES {total:,}")
