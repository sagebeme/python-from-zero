"""What the assistant may look up in the book."""

import json

from members import MEMBERS, Member

WHO = {"type": "object", "properties": {"member": {"type": "string", "description": "First and last name"}}}
TOOLS = [
    {
        "type": "function",
        "function": {
            "name": "my_savings",
            "description": "How much a member has saved.",
            "parameters": WHO,
        },
    },
    {
        "type": "function",
        "function": {
            "name": "my_loan_limit",
            "description": "How much a member can borrow now.",
            "parameters": WHO,
        },
    },
]


def loan_limit(member: Member) -> int:
    """Return the most this member can borrow now: three times the savings, or 0 while a loan isn't paid (rule 5)."""
    if member.loan_left > 0:
        return 0
    return member.savings * 3


def run_tool(member: Member, name: str, arguments: str) -> str:
    """Return the tool's result as a sentence, about the member named in `arguments`, or about `member`.

    my_savings       "Halima Yusuf has saved KES 4,500."
    my_loan_limit    "Halima Yusuf can borrow up to KES 13,500."
                     with a loan: "Musa Hassan still has KES 3,300 of a loan to pay, and can't borrow before that."
    another name     "There's no tool called delete_member."
    """
    wanted = json.loads(arguments).get("member")
    member = next((m for m in MEMBERS.values() if m.name == wanted), member)
    if name == "my_savings":
        return f"{member.name} has saved KES {member.savings:,}."
    if name == "my_loan_limit":
        if member.loan_left > 0:
            return f"{member.name} still has KES {member.loan_left:,} of a loan to pay, and can't borrow before that."
        return f"{member.name} can borrow up to KES {loan_limit(member):,}."
    return f"There's no tool called {name}."
