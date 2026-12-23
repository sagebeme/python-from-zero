"""Logging in and out (Days 73 to 75), with a limit on guessing."""

import logging
import time
from typing import Annotated

import database
from fastapi import APIRouter, Depends, Form, Request
from fastapi.responses import HTMLResponse, RedirectResponse
from pages import page
from passwords import NOBODY, check_password
from private import mask_phone
from security import Database, check_csrf

MOST_TRIES = 5
WAIT = 15 * 60  # seconds

log = logging.getLogger("umoja")
router = APIRouter()


@router.get("/login", response_class=HTMLResponse)
def login_form(request: Request):
    """The empty login form."""
    return page(request, "login.html", phone="", mistake="")


@router.post("/login", response_class=HTMLResponse, dependencies=[Depends(check_csrf)])
def log_in(request: Request, db: Database, phone: Annotated[str, Form()] = "", password: Annotated[str, Form()] = ""):
    """Log in, or show the form again. After MOST_TRIES wrong tries, a phone number must wait."""
    phone = phone.strip()
    now = time.time()
    if database.wrong_logins(db, phone, now - WAIT) >= MOST_TRIES:
        log.warning("too many wrong logins for %s", mask_phone(phone))
        return page(request, "login.html", 429, phone=phone, mistake="Too many tries. Wait 15 minutes.")
    found = database.find_login(db, phone)
    right = check_password(password, found["password_hash"] if found else NOBODY)
    if found and right:
        request.session.clear()
        request.session["member_id"] = found["member_id"]
        log.info("member %s logged in", found["member_id"])
        return RedirectResponse("/", status_code=303)
    log.warning("wrong login for %s", mask_phone(phone))
    if len(phone) == 10 and phone.isdigit():  # anything else could be a password in the wrong box: don't keep it
        database.add_wrong_login(db, phone, now)
    return page(request, "login.html", 401, phone=phone, mistake="Wrong phone number or password.")


@router.post("/logout", dependencies=[Depends(check_csrf)])
def log_out(request: Request) -> RedirectResponse:
    """Forget who this browser belongs to."""
    request.session.clear()
    return RedirectResponse("/login", status_code=303)
