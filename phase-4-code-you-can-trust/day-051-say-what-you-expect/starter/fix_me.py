"""Njeri's reminders. mypy finds two mistakes in here, and Ruff one thing that isn't needed.

It should print:
    Fines: KES 150
    To 0700000104: please bring KES 50
    No phone number for Musa Hassan
"""

import random


def read_fine(text: str) -> int:
    """Return the fine written in `text`, like " 50 "."""
    return text.strip()


def reminder(phones: dict[str, str], name: str, fine: int) -> str:
    """Return the message to send, or a note that there's no phone number for `name`."""
    phone = phones.get(name)
    return "To " + phone + f": please bring KES {fine}"


phones = {"Kevin Mutua": "0700000104", "Halima Yusuf": "0700000105"}
print(f"Fines: KES {read_fine(' 50 ') + read_fine('100')}")
print(reminder(phones, "Kevin Mutua", 50))
print(reminder(phones, "Musa Hassan", 100))
