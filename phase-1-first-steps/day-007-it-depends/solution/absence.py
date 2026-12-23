# Ask how somebody came: on time, late or absent.
# Print the fine: 0, 50 or 100. For any other word, say that you don't know it.
how = input("On time, late or absent? ")
if how == "on time":
    print("Fine: KES 0")
elif how == "late":
    print("Fine: KES 50")
elif how == "absent":
    print("Fine: KES 100")
else:
    print("I don't know that word.")
