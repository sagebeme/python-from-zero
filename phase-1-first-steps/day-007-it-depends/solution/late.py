# Ask how many minutes after 2 pm somebody came. More than 0 minutes means a fine of 50.
minutes = int(input("How many minutes after 2 pm did you come? "))
if minutes > 0:
    print("Fine: KES 50")
else:
    print("No fine. Thank you.")
