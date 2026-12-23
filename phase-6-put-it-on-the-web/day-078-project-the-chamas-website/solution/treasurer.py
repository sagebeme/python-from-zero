"""What only the treasurer does: see everybody, and write payments in the book."""

import re
import sqlite3
from datetime import date
from typing import Annotated

import database
from fastapi import APIRouter, Depends, Form, HTTPException, Request
from fastapi.responses import HTMLResponse, RedirectResponse
from pages import page
from security import Database, Treasurer, check_csrf

KINDS = ("contribution", "fine", "welfare", "joining", "repayment")

router = APIRouter()


def find_mistakes(paid_on: str, amount: str, kind: str, code: str, today: date) -> dict[str, str]:
    """Check what the treasurer typed. All of it is still text. Return a message for each field with a mistake:

    paid_on   "Please choose a date."                    not a date like 2026-12-12
              "That day hasn't come yet."                after `today`
    amount    "Type whole shillings, 1 or more."
    kind      "Please choose what it's for."             not one of KINDS
    code      "An M-Pesa code has 10 capital letters and digits."     but empty is fine: that's cash
    """
    mistakes = {}
    try:
        if date.fromisoformat(paid_on) > today:
            mistakes["paid_on"] = "That day hasn't come yet."
    except ValueError:
        mistakes["paid_on"] = "Please choose a date."
    if not re.fullmatch(r"[0-9]{1,9}", amount) or int(amount) == 0:
        mistakes["amount"] = "Type whole shillings, 1 or more."
    if kind not in KINDS:
        mistakes["kind"] = "Please choose what it's for."
    if code and not re.fullmatch(r"[A-Z0-9]{10}", code):
        mistakes["code"] = "An M-Pesa code has 10 capital letters and digits."
    return mistakes


def treasurer_page(
    request: Request, db: sqlite3.Connection, me: sqlite3.Row, typed: dict[str, str], mistakes: dict[str, str]
) -> HTMLResponse:
    """Everybody's savings, what needs a look, and the form."""
    return page(
        request,
        "treasurer.html",
        422 if mistakes else 200,
        me=me,
        members=database.all_members(db),
        to_check=database.requests_to_check(db),
        kinds=KINDS,
        typed=typed,
        mistakes=mistakes,
    )


@router.get("/treasurer", response_class=HTMLResponse)
def show(request: Request, db: Database, me: Treasurer):
    """The treasurer's page, with an empty form."""
    return treasurer_page(request, db, me, typed={}, mistakes={})


@router.post("/treasurer/payments", response_class=HTMLResponse, dependencies=[Depends(check_csrf)])
def record(
    request: Request,
    db: Database,
    me: Treasurer,
    member_id: Annotated[int, Form()],
    paid_on: Annotated[str, Form()] = "",
    amount: Annotated[str, Form()] = "",
    kind: Annotated[str, Form()] = "",
    code: Annotated[str, Form()] = "",
):
    """Write a payment in the book, or show the form again with what's wrong."""
    if database.find_member(db, member_id) is None:
        raise HTTPException(status_code=404, detail="There is no member with that number.")
    typed = {"member_id": str(member_id), "paid_on": paid_on, "amount": amount, "kind": kind, "code": code}
    mistakes = find_mistakes(paid_on, amount, kind, code, date.today())
    if not mistakes:
        try:
            database.add_payment(db, member_id, paid_on, int(amount), kind, code or None)
            return RedirectResponse("/treasurer", status_code=303)
        except sqlite3.IntegrityError:
            mistakes["code"] = "This M-Pesa code is in the book already."
    return treasurer_page(request, db, me, typed, mistakes)
