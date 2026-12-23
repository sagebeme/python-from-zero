text = "Umoja Savings Group"
vowels = 0
for letter in text.lower():
    if letter in "aeiou":
        vowels += 1
print(f"{vowels} vowels")
