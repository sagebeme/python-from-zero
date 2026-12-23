# It should print one line: Fines: KES 100
# The mistake is inside the function.
def fine_for(minutes_late):
    """Return the fine in shillings: 50 for coming late, 0 for coming on time."""
    if minutes_late > 0:
        print(50)
    else:
        print(0)


total = fine_for(10) + fine_for(0) + fine_for(25)
print(f"Fines: KES {total}")
