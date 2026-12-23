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
    # request.session is a dictionary. login() below puts "member_id" in it. It may be missing,
    # and the member may have left since: then
    #     raise HTTPException(status_code=303, headers={"Location": "/login"})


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
    # 1. Find the login for this phone number. It may be None.
    # 2. Check the password against its password_hash. For None, check against NOBODY, so that it takes as long.
    # 3. Right: clear the session, put the member's id in it as "member_id", and redirect to / with 303.
    # 4. Wrong: login.html again with `phone` and the mistake "Wrong phone number or password.", status 401.


# POST /logout: clear the session, and redirect to /login with 303.
