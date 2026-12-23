members = 4
months = 3
print(" ", end="")
for month in range(1, months + 1):
    print(f"{month:>8}", end="")
print()
for member in range(1, members + 1):
    print(member, end="")
    for month in range(1, months + 1):
        print(f"{member * month * 500:>8,}", end="")
    print()
