# Pick one of these four, each with the same chance: Halima, Kevin, Zawadi, Musa.
# Print one line, like: Zawadi hosts the June meeting.
import random

number = random.randint(1, 4)
if number == 1:
    name = "Halima"
elif number == 2:
    name = "Kevin"
elif number == 3:
    name = "Zawadi"
else:
    name = "Musa"
print(f"{name} hosts the June meeting.")
