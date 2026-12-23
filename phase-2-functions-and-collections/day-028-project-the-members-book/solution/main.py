# The menu. The thinking is in book.py.
from book import add_member, pay, ranking, search, total_savings

members = [
    {"name": "Njeri Kamau", "phone": "0700000103", "savings": 6000},
    {"name": "Kevin Mutua", "phone": "0700000104", "savings": 1500},
    {"name": "Halima Yusuf", "phone": "0700000105", "savings": 4500},
]

while True:
    print()
    print("1 Add a member   2 Write down a payment   3 Search   4 Ranking   5 Total   0 Stop")
    choice = input("Your choice: ").strip()
    if choice == "0":
        print("Asante!")
        break
    elif choice == "1":
        name = input("Name: ")
        phone = input("Phone: ")
        member = add_member(members, name, phone)
        if member is None:
            print("Not added. Check the name and the number.")
        else:
            print(f"Added {member['name']}.")
    elif choice == "2":
        phone = input("Phone: ")
        typed = input("Amount: ").strip()
        member = None
        if typed.isdigit():
            member = pay(members, phone, int(typed))
        if member is None:
            print("Not written down. Check the number and the amount.")
        else:
            print(f"{member['name']} now has KES {member['savings']:,}.")
    elif choice == "3":
        found = search(members, input("Part of the name: ").strip())
        for member in found:
            print(f"{member['name']}, {member['phone']}, KES {member['savings']:,}")
        if len(found) == 0:
            print("Nobody found.")
    elif choice == "4":
        for number, member in enumerate(ranking(members), start=1):
            print(f"{number}. {member['name']}: KES {member['savings']:,}")
    elif choice == "5":
        print(f"Together: KES {total_savings(members):,}")
    else:
        print("Please choose 0 to 5.")
