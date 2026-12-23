"""What the assistant may look up in the book, only for the member who is logged in."""

from members import Member

NO_ARGUMENTS = {"type": "object", "properties": {}}
TOOLS = [
    {
        "type": "function",
        "function": {
            "name": "my_savings",
            "description": "How much the member who is asking has saved.",
            "parameters": NO_ARGUMENTS,
        },
    },
    {
        "type": "function",
        "function": {
            "name": "my_loan_limit",
            "description": "How much the member who is asking can borrow now.",
            "parameters": NO_ARGUMENTS,
        },
    },
]


def loan_limit(member: Member) -> int:
    """Return the most this member can borrow now: three times the savings, or 0 while a loan isn't paid (rule 5)."""
    if member.loan_left > 0:
        return 0
    return member.savings * 3


def run_tool(member: Member, name: str) -> str:
    """Return the tool's result as a sentence, always about `member`. The model can't choose anybody else.

    my_savings       "Halima Yusuf has saved KES 4,500."
    my_loan_limit    "Halima Yusuf can borrow up to KES 13,500."
                     with a loan: "Musa Hassan still has KES 3,300 of a loan to pay, and can't borrow before that."
    another name     "There's no tool called delete_member."
    """
    if name == "my_savings":
        return f"{member.name} has saved KES {member.savings:,}."
    if name == "my_loan_limit":
        if member.loan_left > 0:
            return f"{member.name} still has KES {member.loan_left:,} of a loan to pay, and can't borrow before that."
        return f"{member.name} can borrow up to KES {loan_limit(member):,}."
    return f"There's no tool called {name}."
