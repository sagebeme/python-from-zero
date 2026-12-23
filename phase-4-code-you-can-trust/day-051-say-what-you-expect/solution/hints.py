"""These functions work, and their type hints say what goes in and what comes out."""


def fine_total(late: int, absent: int) -> int:
    """Return the fines for `late` late arrivals (50 each) and `absent` missed meetings (100 each)."""
    return late * 50 + absent * 100


def show(amount: int) -> str:
    """Return an amount the way people read it: KES 1,500."""
    return f"KES {amount:,}"


def find_phone(phones: dict[str, str], name: str) -> str | None:
    """Return the phone number of `name` from the dictionary `phones`, or None if it isn't there."""
    return phones.get(name)


def biggest_first(savings: dict[str, int]) -> list[tuple[str, int]]:
    """Return pairs of name and shillings from the dictionary `savings`, with the most savings first."""
    return sorted(savings.items(), key=lambda pair: pair[1], reverse=True)


def print_all(names: list[str]) -> None:
    """Print every name of a list on its own line. It returns nothing."""
    for name in names:
        print(name)
