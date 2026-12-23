members = 12
contribution = 500
late = 2
fine = 50
contributions = members * contribution
fines = late * fine
total = contributions + fines
print(f"Contributions: KES {contributions:,}")
print(f"Fines: KES {fines:,}")
print(f"Total: KES {total:,}")
