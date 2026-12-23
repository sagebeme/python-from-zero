"""Let the model use two of our functions: look up savings, and work out what a loan costs."""

import json
import os

from openai import OpenAI
from pydantic import BaseModel, Field, ValidationError

SYSTEM = (
    "You help Mama Atieno, the treasurer of Umoja. Use the tools for every amount of money, and never work it out "
    "yourself. Answer in one or two short sentences."
)
SAVINGS = {"Halima Yusuf": 4500, "Kevin Mutua": 1000, "Njeri Kamau": 12000}


def get_savings(member: str) -> dict:
    """Return the member's savings. Raises ValueError if there's no such member."""
    if member not in SAVINGS:
        raise ValueError(f"There's no member called {member}. The members are: {', '.join(SAVINGS)}.")
    return {"member": member, "savings": SAVINGS[member]}


def loan_cost(amount: int) -> dict:
    """Return the interest of a loan (10 percent, once) and the total to pay back, in whole shillings."""
    interest = amount * 10 // 100
    return {"amount": amount, "interest": interest, "total": amount + interest}


class SavingsArguments(BaseModel):
    """What get_savings needs."""

    member: str = Field(description="First and last name, like Halima Yusuf")


class LoanArguments(BaseModel):
    """What loan_cost needs: `amount`, a whole number above 0. Describe it for the model, as in SavingsArguments."""

    amount: int = Field(gt=0, description="The amount to borrow, in whole Kenyan shillings")


# Every tool the model may use: its name, then the function, the arguments it needs, and what it's for.
TOOLS = {
    "get_savings": (get_savings, SavingsArguments, "Look up how much a member has saved, in Kenyan shillings."),
    "loan_cost": (loan_cost, LoanArguments, "Work out the interest of a loan and the total to pay back."),
}


def describe(name: str) -> dict:
    """Return the description of one tool in the form the AI service wants:

    {"type": "function", "function": {"name": ..., "description": ..., "parameters": ...}}

    The parameters are the JSON Schema of the tool's arguments (Day 86: model_json_schema).
    """
    _, arguments, description = TOOLS[name]
    function = {"name": name, "description": description, "parameters": arguments.model_json_schema()}
    return {"type": "function", "function": function}


def run_tool(name: str, arguments: str) -> str:
    """Run the tool `name` with `arguments`, a JSON text written by the model. Return the result as JSON text.

    It never raises for the model's mistakes. It returns {"error": "..."} instead, so that the model can read what
    went wrong: for a tool that isn't in TOOLS, for arguments that are broken or don't fit, and for a ValueError
    from the function itself.
    """
    if name not in TOOLS:
        return json.dumps({"error": f"There's no tool called {name}. The tools are: {', '.join(TOOLS)}."})
    function, needed, _ = TOOLS[name]
    try:
        checked = needed.model_validate_json(arguments)
        return json.dumps(function(**checked.model_dump()))
    except ValidationError as error:
        return json.dumps({"error": f"Wrong arguments: {error}"})
    except ValueError as error:
        return json.dumps({"error": str(error)})


def answer(client: OpenAI, model: str, question: str) -> str:
    """Answer the question, letting the model use the tools once.

    1. Send the question with the descriptions of all tools.
    2. If the reply asks for no tool, return its text.
    3. Otherwise add the reply to the messages, run every tool it asks for, and add each result as a message
       {"role": "tool", "tool_call_id": the call's id, "content": the result}.
    4. Send everything again, and return the text of that reply.
    """
    messages = [{"role": "system", "content": SYSTEM}, {"role": "user", "content": question}]
    tools = [describe(name) for name in TOOLS]
    reply = client.chat.completions.create(model=model, messages=messages, tools=tools).choices[0].message
    if not reply.tool_calls:
        return reply.content or ""
    messages.append(reply.model_dump(exclude_none=True))
    for call in reply.tool_calls:
        result = run_tool(call.function.name, call.function.arguments)
        messages.append({"role": "tool", "tool_call_id": call.id, "content": result})
    reply = client.chat.completions.create(model=model, messages=messages, tools=tools).choices[0].message
    return reply.content or ""


def main() -> None:
    """Answer questions until you press Enter on an empty line."""
    client = OpenAI(base_url=os.environ["AI_BASE_URL"], api_key=os.environ["AI_API_KEY"])
    while question := input("Ask> ").strip():
        print(answer(client, os.environ["AI_MODEL"], question))


if __name__ == "__main__":
    main()
