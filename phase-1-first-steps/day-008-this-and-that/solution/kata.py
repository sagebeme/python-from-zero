# Ask for a year, and say whether it has a 29 February. The three rules are in the lesson.
year = int(input("Which year? "))
if (year % 4 == 0 and year % 100 != 0) or year % 400 == 0:
    print(f"{year} has a 29 February.")
else:
    print(f"{year} has no 29 February.")
