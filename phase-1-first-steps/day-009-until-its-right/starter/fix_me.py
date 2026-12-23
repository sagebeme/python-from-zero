# It should print: Paid back in 3 months.
# This one never ends. Press Ctrl and C to stop it.
owed = 9900
months = 0
while owed > 0:
    months = months + 1
    owed = 9900 - 3300
print(f"Paid back in {months} months.")
