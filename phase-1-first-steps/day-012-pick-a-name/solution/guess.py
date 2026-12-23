# Pick a secret number from 1 to 20. Ask for guesses until one is right.
# Say "Too low." or "Too high." each time, and count the guesses.
import random

secret = random.randint(1, 20)
guesses = 0
while True:
    guess = int(input("Your guess, from 1 to 20: "))
    guesses += 1
    if guess == secret:
        break
    elif guess < secret:
        print("Too low.")
    else:
        print("Too high.")
print(f"Right. You needed {guesses} guesses.")
