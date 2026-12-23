# Ask for the hour, from 5 to 23, and print the right greeting. The table is in the lesson.
hour = int(input("What hour is it? "))
if hour < 12:
    print("Habari ya asubuhi")
elif hour < 16:
    print("Habari ya mchana")
elif hour < 19:
    print("Habari ya jioni")
else:
    print("Habari ya usiku")
