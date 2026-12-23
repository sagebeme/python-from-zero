# Ask how many members came, and then how many of them came late.
# Print what we collect: 500 from everybody who came, and 50 more from everybody who was late.
came = int(input("How many members came? "))
late = int(input("How many of them came late? "))
total = came * 500 + late * 50
print(f"We collect KES {total:,}")
