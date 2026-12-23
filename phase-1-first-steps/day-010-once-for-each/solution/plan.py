# Ask for a number of months. Show the savings after each month, with 500 a month.
months = int(input("How many months? "))
saved = 0
for month in range(1, months + 1):
    saved += 500
    print(f"Month {month}: KES {saved:,}")
