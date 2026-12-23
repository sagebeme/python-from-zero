# A times table with three rows. The first row should be 1 2 3 4 5, and the last one 3 6 9 12 15.
for a in range(1, 4):
    for b in range(1, 6):
        print(f"{a * b:>4}", end="")
        print()
