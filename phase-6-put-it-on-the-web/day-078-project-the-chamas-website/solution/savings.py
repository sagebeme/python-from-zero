"""What a member sees and does: their own savings, and paying by M-Pesa."""

import hmac
import logging
import sqlite3
from datetime import date
from typing import Annotated, Any

import database
from fastapi import APIRouter, Body, Depends, Form, HTTPException, Request
from fastapi.responses import HTMLResponse, RedirectResponse
from mpesa import MpesaError, ask_for_payment
from pages import page
from payments import read_callback, record_callback, save_request
from security import Database, Member, check_csrf

log = logging.getLogger("umoja")
router = APIRouter()
ACCEPTED = {"ResultCode": 0, "ResultDesc": "Accepted"}



def member_page(
    request: Request, db: sqlite3.Connection, me: sqlite3.Row, member: sqlite3.Row, mistake: str = "", status: int = 200
) -> HTMLResponse:
    """The page of `member`, shown to `me`."""
    return page(
        request,
        "member.html",
        status,
        me=me,
        member=member,
        savings=database.savings_of(db, member["id"]),
        payments=database.payments_of(db, member["id"]),
        asked=database.requests_of(db, member["id"]),
        mistake=mistake,
    )


@router.get("/", response_class=HTMLResponse)
def my_page(request: Request, db: Database, me: Member):
    """The member's own page."""
    return member_page(request, db, me, me)


@router.get("/members/{member_id}", response_class=HTMLResponse)
def one_member(request: Request, member_id: int, db: Database, me: Member):
    """One member's page: for that member, and for the treasurer."""
    if me["role"] != "treasurer" and me["id"] != member_id:
        raise HTTPException(status_code=403, detail="This page belongs to another member.")
    member = database.find_member(db, member_id)
    if member is None:
        raise HTTPException(status_code=404, detail="There is no member with that number.")
    return member_page(request, db, me, member)


@router.post("/pay", response_class=HTMLResponse, dependencies=[Depends(check_csrf)])
def pay(request: Request, db: Database, me: Member, amount: Annotated[int, Form(gt=0, le=250_000)]):
    """Ask M-Pesa to ask this member for a contribution. Nothing is paid yet when this is done."""
    settings = request.app.state.settings
    callback_url = f"{settings.our_url}/mpesa/callback/{settings.callback_secret}"
    try:
        checkout_id = ask_for_payment(settings.mpesa_url, me["phone"], amount, callback_url)
    except MpesaError as error:
        return member_page(request, db, me, me, mistake=f"{error} Nothing was paid.", status=502)
    save_request(db, checkout_id, me["id"], amount)
    return RedirectResponse("/", status_code=303)


@router.post("/mpesa/callback/{secret}")
def mpesa_callback(
    request: Request, secret: str, db: Database, body: Annotated[Any, Body()] = None
) -> dict[str, Any]:
    """M-Pesa tells us how a payment ended. The answer is always the same."""
    if not hmac.compare_digest(secret.encode(), request.app.state.settings.callback_secret.encode()):
        log.warning("callback with a wrong secret")
        return ACCEPTED
    try:
        callback = read_callback(body)
        outcome = record_callback(db, callback, date.today())
        level = logging.INFO if outcome in ("paid", "failed") else logging.WARNING
        log.log(level, "callback %s: %s, receipt %s", callback.checkout_id, outcome, callback.receipt)
    except ValueError:
        log.warning("callback that can't be read")
    return ACCEPTED
