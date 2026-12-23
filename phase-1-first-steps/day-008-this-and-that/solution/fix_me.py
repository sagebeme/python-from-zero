# "yes" and "y" mean that the member told the secretary. Everything else means a fine.
answer = input("Did they tell the secretary (yes or no)? ")
if answer == "yes" or answer == "y":
    print("No fine.")
else:
    print("Fine: KES 100")
