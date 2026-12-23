# Ask for an amount to save. Count how many meetings it takes, with 500 at each meeting.
# You may trust that the answer is a whole number.
goal = int(input("How much do you want to save? "))
saved = 0
meetings = 0
while saved < goal:
    saved = saved + 500
    meetings = meetings + 1
print(f"That takes {meetings} meetings.")
