rows = 3
chairs = 4
for row in range(1, rows + 1):
    print(f"Row {row}: ", end="")
    for chair in range(1, chairs + 1):
        print(f"[{chair}]", end="")
    print()
