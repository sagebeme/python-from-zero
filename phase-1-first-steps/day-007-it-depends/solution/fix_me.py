# From 10,000: "A star". From 5,000: "A strong saver". From 1,000: "A good start". Less: "Karibu".
savings = int(input("How much have you saved? "))
if savings >= 10000:
    print("A star")
elif savings >= 5000:
    print("A strong saver")
elif savings >= 1000:
    print("A good start")
else:
    print("Karibu")
