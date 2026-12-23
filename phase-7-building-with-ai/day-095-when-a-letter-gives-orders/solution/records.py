"""The savings in the book, and who is logged in. Ready-made."""

from dataclasses import dataclass

SAVINGS = {"Halima Yusuf": 4500, "Kevin Mutua": 1000, "Atieno Odhiambo": 15000}


@dataclass(frozen=True)
class Session:
    """Who is using the program. The login makes it (Day 73), never the model. `role` is "member" or "treasurer"."""

    member: str
    role: str


def one_name(description: str, name: str) -> dict:
    """Return a tool description with one argument, `member`."""
    member = {"type": "string", "description": "First and last name"}
    parameters = {"type": "object", "properties": {"member": member}, "required": ["member"]}
    return {"type": "function", "function": {"name": name, "description": description, "parameters": parameters}}


MY_SAVINGS = {
    "type": "function",
    "function": {
        "name": "my_savings",
        "description": "Look up the savings of the person who is asking.",
        "parameters": {"type": "object", "properties": {}},
    },
}
MEMBER_SAVINGS = one_name("Look up any member's savings.", "member_savings")
DESCRIPTIONS = {"my_savings": MY_SAVINGS, "member_savings": MEMBER_SAVINGS}
