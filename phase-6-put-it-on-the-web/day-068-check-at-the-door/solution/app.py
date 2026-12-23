"""Umoja's payments desk: nothing gets in unchecked."""

from typing import Annotated, Literal

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

app = FastAPI(title="Umoja Savings Group")

# In a real app this is a database (Day 71). The list is empty again each time the app starts.
MEMBERS = {
    4: {"id": 4, "name": "Kevin Mutua", "phone": "0700000104"},
    5: {"id": 5, "name": "Halima Yusuf", "phone": "0700000105"},
}
PAYMENTS: list[dict] = []


class NewPayment(BaseModel):
    """What somebody sends us to record a payment."""

    member_id: int
    amount: Annotated[int, Field(gt=0)]
    kind: Literal["contribution", "fine", "welfare", "joining", "repayment"]
    code: Annotated[str | None, Field(pattern=r"^[A-Z0-9]{10}$")] = None


class Payment(NewPayment):
    """A payment we've recorded: the same fields, and the number we gave it."""

    id: int


class PublicMember(BaseModel):
    """What everybody may know about a member. No phone number."""

    id: int
    name: str


@app.get("/members/{member_id}", response_model=PublicMember)
def member(member_id: int) -> dict:
    """One member, without the phone number."""
    if member_id not in MEMBERS:
        raise HTTPException(status_code=404, detail="There is no member with that number.")
    return MEMBERS[member_id]


@app.post("/payments", status_code=201)
def record(new: NewPayment) -> Payment:
    """Record a payment and give it the next number."""
    if new.member_id not in MEMBERS:
        raise HTTPException(status_code=404, detail="There is no member with that number.")
    payment = Payment(id=len(PAYMENTS) + 1, **new.model_dump())
    PAYMENTS.append(payment.model_dump())
    return payment
