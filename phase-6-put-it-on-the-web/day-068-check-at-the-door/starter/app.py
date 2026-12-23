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

    # member_id: a whole number
    # amount: a whole number above 0
    # kind: one of "contribution", "fine", "welfare", "joining", "repayment"
    # code: an M-Pesa code (10 capital letters and digits), or None. None when it's left out


class Payment(NewPayment):
    """A payment we've recorded: the same fields, and the number we gave it."""



class PublicMember(BaseModel):
    """What everybody may know about a member. No phone number."""



# GET /members/{member_id}: the member, through PublicMember. 404 when there's no such member.

# POST /payments: record a NewPayment. 404 when there's no such member. Answer 201 and the Payment.
