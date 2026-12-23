# It should print:
# Kevin owes KES 500. Please pay in 3 days.
# Achieng owes KES 1,000. Please pay in 7 days.
def reminder(name, owes, days):
    """Return a friendly reminder. Usually there are 7 days left to pay."""
    return f"{name} owes KES {owes:,}. Please pay in {days} days."


print(reminder("Kevin", 3, 500))
print(reminder("Achieng", 1000))
