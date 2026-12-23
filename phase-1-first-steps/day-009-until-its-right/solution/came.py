# Ask how many members came, until the answer is a whole number from 0 to 12.
# Then print: 9 members came.
while True:
    answer = input("How many members came? ")
    if answer.isdigit() and int(answer) <= 12:
        break
    print("Please type a whole number from 0 to 12.")
came = int(answer)
print(f"{came} members came.")
