# Njeri writes two points for the next meeting, and adds a third one later.
# At the end the file must hold all three. Change one line.
with open("agenda.txt", "w", encoding="utf-8") as file:
    file.write("1. Contributions\n")
    file.write("2. Halima's loan\n")

with open("agenda.txt", "a", encoding="utf-8") as file:
    file.write("3. The welfare fund\n")

with open("agenda.txt", encoding="utf-8") as file:
    print(file.read())
