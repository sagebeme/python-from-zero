"""Umoja's website: paying by M-Pesa. Only the payment part: Day 78 puts it behind the login."""

import hmac
import logging
import os
import sqlite3
from datetime import date
from typing import Annotated, Any

import database
from fastapi import Body, Depends, FastAPI, Form, HTTPException, Request
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from mpesa import MpesaError, ask_for_payment
from payments import read_callback, record_callback, save_request
from settings import read_settings

logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(name)s: %(message)s")
log = logging.getLogger("umoja")

settings = read_settings(os.environ)
database.create_if_missing(database.DATABASE)

app = FastAPI(title="Umoja Savings Group")
app.mount("/static", StaticFiles(directory="static"), name="static")
templates = Jinja2Templates(directory="templates")
templates.env.filters["kes"] = lambda amount: f"KES {amount:,}"

Database = Annotated[sqlite3.Connection, Depends(database.get_db)]
ACCEPTED = {"ResultCode": 0, "ResultDesc": "Accepted"}


def pay_page(request: Request, db: sqlite3.Connection, mistake: str = "", status_code: int = 200) -> HTMLResponse:
    """The form, and what became of the last payments."""
    context = {"members": database.member_names(db), "requests": database.last_requests(db), "mistake": mistake}
    return templates.TemplateResponse(request, "pay.html", context, status_code=status_code)


@app.get("/", response_class=HTMLResponse)
def home(request: Request, db: Database):
    """The page to pay."""
    return pay_page(request, db)


@app.post("/pay", response_class=HTMLResponse)
def pay(
    request: Request, db: Database, member_id: Annotated[int, Form()], amount: Annotated[int, Form(gt=0, le=250_000)]
):
    """Ask M-Pesa to ask the member. Nothing is paid yet when this is done."""
    member = database.find_member(db, member_id)
    if member is None:
        raise HTTPException(status_code=404, detail="There is no member with that number.")
    callback_url = f"{settings.our_url}/mpesa/callback/{settings.callback_secret}"
    try:
        checkout_id = ask_for_payment(settings.mpesa_url, member["phone"], amount, callback_url)
    except MpesaError as error:
        return pay_page(request, db, mistake=f"{error} Nothing was paid.", status_code=502)
    save_request(db, checkout_id, member_id, amount)
    return RedirectResponse("/", status_code=303)


@app.post("/mpesa/callback/{secret}")
def mpesa_callback(secret: str, db: Database, body: Annotated[Any, Body()] = None) -> dict[str, Any]:
    """M-Pesa tells us how a payment ended. The answer is always the same: thank you."""
    if not hmac.compare_digest(secret.encode(), settings.callback_secret.encode()):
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
