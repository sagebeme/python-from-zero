"""Umoja's website: logging in and out."""

import secrets
import sqlite3
from typing import Annotated

import database
from fastapi import Depends, FastAPI, Form, HTTPException, Request
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from passwords import NOBODY, check_password
from starlette.middleware.sessions import SessionMiddleware

database.create_if_missing(database.DATABASE)

app = FastAPI(title="Umoja Savings Group")
app.mount("/static", StaticFiles(directory="static"), name="static")
templates = Jinja2Templates(directory="templates")
templates.env.filters["kes"] = lambda amount: f"KES {amount:,}"

# The key that signs the cookies. It's new each time the app starts, so a restart logs everybody out. Day 75 mends that.
app.add_middleware(SessionMiddleware, secret_key=secrets.token_hex(32))

Database = Annotated[sqlite3.Connection, Depends(database.get_db)]


def current_member(request: Request, db: Database) -> sqlite3.Row:
    """The member who is logged in. Anybody else is sent to /login."""
    member = database.find_member(db, request.session.get("member_id", 0))
    if member is None:
        raise HTTPException(status_code=303, headers={"Location": "/login"})
    return member


Member = Annotated[sqlite3.Row, Depends(current_member)]


@app.get("/", response_class=HTMLResponse)
def my_page(request: Request, db: Database, member: Member):
    """The page of the member who's logged in."""
    savings = database.savings_of(db, member["id"])
    return templates.TemplateResponse(request, "me.html", {"member": member, "savings": savings})


@app.get("/login", response_class=HTMLResponse)
def login_form(request: Request):
    """The empty login form."""
    return templates.TemplateResponse(request, "login.html", {"phone": "", "mistake": ""})


@app.post("/login", response_class=HTMLResponse)
def login(request: Request, db: Database, phone: Annotated[str, Form()] = "", password: Annotated[str, Form()] = ""):
    """Log in, or show the form again with one message for every kind of mistake."""
    found = database.find_login(db, phone.strip())
    right = check_password(password, found["password_hash"] if found else NOBODY)
    if found and right:
        request.session.clear()
        request.session["member_id"] = found["member_id"]
        return RedirectResponse("/", status_code=303)
    typed = {"phone": phone, "mistake": "Wrong phone number or password."}
    return templates.TemplateResponse(request, "login.html", typed, status_code=401)


@app.post("/logout")
def logout(request: Request) -> RedirectResponse:
    """Forget who this browser belongs to."""
    request.session.clear()
    return RedirectResponse("/login", status_code=303)
