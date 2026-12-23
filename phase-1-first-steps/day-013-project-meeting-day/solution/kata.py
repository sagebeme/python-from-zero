name = "Halima"
amount = 1500
price = f"KES {amount:,}"
dots = "." * (30 - len(name) - len(price))
print(f"{name}{dots}{price}")
