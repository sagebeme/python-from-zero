# Three fines, added up. With 50, 100 and 50 it should end with: Fines: KES 200
for number in range(1, 4):
    total = 0
    total += int(input(f"Fine {number}: "))
print(f"Fines: KES {total}")
