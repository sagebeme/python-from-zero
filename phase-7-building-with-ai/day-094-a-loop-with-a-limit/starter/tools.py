"""The chama's book, and the tools the agent may use. Ready-made: read it, then work in agent.py."""

import json
from collections.abc import Callable
from dataclasses import dataclass, field

from pydantic import BaseModel, Field


@dataclass
class Tool:
    """One tool. `changes` is True if it changes the book, so that a person has to say yes first."""

    name: str
    description: str
    arguments: type[BaseModel]
    function: Callable[..., dict]
    changes: bool = False

    def describe(self) -> dict:
        """Return the description the AI service wants (Day 93)."""
        function = {
            "name": self.name,
            "description": self.description,
            "parameters": self.arguments.model_json_schema(),
        }
        return {"type": "function", "function": function}

    def check(self, arguments: str) -> dict:
        """Return the arguments as a dictionary. Raises ValueError if the JSON is broken or doesn't fit."""
        return self.arguments.model_validate_json(arguments).model_dump()


class MemberArguments(BaseModel):
    """A member's name."""

    member: str = Field(description="First and last name, like Halima Yusuf")


class LoanArguments(BaseModel):
    """A loan's amount."""

    amount: int = Field(gt=0, description="The amount to borrow, in whole shillings")


class PaymentArguments(BaseModel):
    """A payment."""

    member: str = Field(description="First and last name, like Halima Yusuf")
    amount: int = Field(gt=0, description="The amount paid, in whole shillings")


@dataclass
class Book:
    """Savings by name, and a list of the payments recorded today."""

    savings: dict[str, int] = field(default_factory=lambda: {"Halima Yusuf": 4500, "Kevin Mutua": 1000})
    payments: list[tuple[str, int]] = field(default_factory=list)

    def get_savings(self, member: str) -> dict:
        """Return a member's savings, and the most they may borrow. Raises ValueError for an unknown name."""
        if member not in self.savings:
            raise ValueError(f"There's no member called {member}.")
        savings = self.savings[member]
        return {"member": member, "savings": savings, "loan_limit": savings * 3}

    def record_payment(self, member: str, amount: int) -> dict:
        """Add a payment to a member's savings. Raises ValueError if there's no such member."""
        self.get_savings(member)
        self.savings[member] += amount
        self.payments.append((member, amount))
        return {"recorded": amount, "member": member, "new_total": self.savings[member]}


def loan_cost(amount: int) -> dict:
    """Return the interest of a loan (10 percent, once) and the total to pay back."""
    interest = amount * 10 // 100
    return {"amount": amount, "interest": interest, "total": amount + interest}


def make_tools(book: Book) -> dict[str, Tool]:
    """Return the tools that work on this book, by name."""
    tools = [
        Tool("get_savings", "Look up a member's savings and loan limit.", MemberArguments, book.get_savings),
        Tool("loan_cost", "Work out a loan's interest and the total to pay back.", LoanArguments, loan_cost),
        Tool("record_payment", "Write a payment in the book.", PaymentArguments, book.record_payment, changes=True),
    ]
    return {tool.name: tool for tool in tools}


def as_text(result: dict) -> str:
    """Return a tool's result as JSON text, ready for a message."""
    return json.dumps(result)
