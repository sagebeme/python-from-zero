# Njeri's program should add up the good amounts, and name the bad one. It says that every amount is bad.
# 1. Make the except catch only what you expect: a text that isn't a number.
# 2. Run it again. Now Python can tell you the real mistake. Mend it.
total = 0
for text in ["500", "five hundred", "700"]:
    try:
        total = total + int(text)
    except ValueError:
        print(f"Not a number: {text}")
print(f"Total: {total}")
