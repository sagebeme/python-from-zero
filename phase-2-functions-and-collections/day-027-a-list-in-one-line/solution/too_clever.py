def reminders(members, paid):
    """Return a list of reminders for everyone who hasn't paid the full 500 this month.

    `paid` is a dictionary: the phone number, and what came from it. Who paid nothing isn't in it.
    """
    lines = []
    for member in members:
        name = member["name"]
        phone = member["phone"]
        if phone not in paid:
            lines.append(f"{name}: nothing yet")
        elif paid[phone] < 500:
            missing = 500 - paid[phone]
            lines.append(f"{name}: {missing} missing")
    return lines


halima = {"name": "Halima", "phone": "0700000105", "savings": 4500}
kevin = {"name": "Kevin", "phone": "0700000104", "savings": 1500}
njeri = {"name": "Njeri", "phone": "0700000103", "savings": 6000}
print(reminders([halima, kevin, njeri], {"0700000105": 500, "0700000104": 200}))
