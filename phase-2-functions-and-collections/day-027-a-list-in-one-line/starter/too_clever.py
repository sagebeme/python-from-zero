def reminders(members, paid):
    """Return a list of reminders for everyone who hasn't paid the full 500 this month.

    `paid` is a dictionary: the phone number, and what came from it. Who paid nothing isn't in it.
    """
    return [m["name"] + ": " + ("nothing yet" if m["phone"] not in paid else f"{500 - paid[m['phone']]} missing")
            for m in members if m["phone"] not in paid or paid[m["phone"]] < 500]


halima = {"name": "Halima", "phone": "0700000105", "savings": 4500}
kevin = {"name": "Kevin", "phone": "0700000104", "savings": 1500}
njeri = {"name": "Njeri", "phone": "0700000103", "savings": 6000}
print(reminders([halima, kevin, njeri], {"0700000105": 500, "0700000104": 200}))
