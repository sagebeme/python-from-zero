# Toss a coin 100 times. Print how many heads there were, and how many tails.
import random

heads = 0
tails = 0
while heads + tails < 100:
    if random.randint(1, 2) == 1:
        heads += 1
    else:
        tails += 1
print(f"Heads: {heads}")
print(f"Tails: {tails}")
