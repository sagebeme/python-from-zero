# The menu. The thinking is in book.py. When you need its functions, add a line up here, for example:
# from book import add_member, pay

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
        break
    # Your lines for the choices 1 to 5 go here, and an else for anything else.
