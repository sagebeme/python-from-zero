# Umoja has 12 members. Ask how many are present, and then how many agree.
# At least 8 must be present, and more than half of those present must agree.
present = int(input("How many are present? "))
agree = int(input("How many agree? "))
if present < 8:
    print("Not enough members present.")
elif agree * 2 > present:
    print("The group agrees.")
else:
    print("The group doesn't agree.")
