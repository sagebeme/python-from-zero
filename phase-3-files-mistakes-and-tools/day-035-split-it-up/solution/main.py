"""Share what's in the box. This file only puts the parts together."""

from umoja.money import kes, share
from umoja.people import first_name, phone_of


def main():
    """Print what each member gets, and what's left."""
    each, left = share(10000, 3)
    for member in ["Halima Yusuf", "Kevin Mutua", "Njeri Kamau"]:
        print(f"{first_name(member)} ({phone_of(member)}) gets {kes(each)}")
    print(f"Left in the box: {kes(left)}")


if __name__ == "__main__":
    main()
