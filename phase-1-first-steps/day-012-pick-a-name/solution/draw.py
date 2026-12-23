# Ask for a number and use it as the seed. Then pick a member number from 1 to 12.
# Print one line, like: Member 7 gets the first loan.
import random

seed = int(input("Which number did the group agree on? "))
random.seed(seed)
member = random.randint(1, 12)
print(f"Member {member} gets the first loan.")
