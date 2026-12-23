"""Umoja's website: everybody sees what they may see."""

import secrets
from datetime import date
from typing import Annotated

import database
from fastapi import Depends, FastAPI, Form, HTTPException, Request
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from passwords import NOBODY, check_password
from security import Database, Member, Treasurer, check_csrf, csrf_token
from starlette.middleware.sessions import SessionMiddleware

database.create_if_missing(database.DATABASE)

app = FastAPI(title="Umoja Savings Group")
app.mount("/static", StaticFiles(directory="static"), name="static")
app.add_middleware(SessionMiddleware, secret_key=secrets.token_hex(32))
templates = Jinja2Templates(directory="templates")
templates.env.filters["kes"] = lambda amount: f"KES {amount:,}"


def page(request: Request, name: str, status_code: int = 200, **context) -> HTMLResponse:
    """Fill in a template. Every page also gets `csrf`, for its forms."""
    return templates.TemplateResponse(request, name, {"csrf": csrf_token(request), **context}, status_code=status_code)


@app.get("/login", response_class=HTMLResponse)
def login_form(request: Request):
    """The empty login form."""
    return page(request, "login.html", phone="", mistake="")


@app.post("/login", response_class=HTMLResponse, dependencies=[Depends(check_csrf)])
def login(request: Request, db: Database, phone: Annotated[str, Form()] = "", password: Annotated[str, Form()] = ""):
    """Log in, or show the form again with one message for every kind of mistake."""
    found = database.find_login(db, phone.strip())
    right = check_password(password, found["password_hash"] if found else NOBODY)
    if found and right:
        request.session.clear()
        request.session["member_id"] = found["member_id"]
        return RedirectResponse("/", status_code=303)
    return page(request, "login.html", 401, phone=phone, mistake="Wrong phone number or password.")


@app.post("/logout", dependencies=[Depends(check_csrf)])
def logout(request: Request) -> RedirectResponse:
    """Forget who this browser belongs to."""
    request.session.clear()
    return RedirectResponse("/login", status_code=303)


@app.get("/")
def home(member: Member) -> RedirectResponse:
    """The treasurer starts at the list, everybody else at their own page."""
    start = "/treasurer" if member["role"] == "treasurer" else f"/members/{member['id']}"
    return RedirectResponse(start, status_code=303)


@app.get("/members/{member_id}", response_class=HTMLResponse)
def member_page(request: Request, member_id: int, member: Member, db: Database):
    """A member's payments: for the member, and for the treasurer."""
    # `member` is who's asking, `member_id` is whose page they want.
    # 1. Somebody else's page, and not the treasurer: 403, "This page belongs to another member."
    # 2. No such member: 404, "There is no member with that number."
    # 3. Else: page(request, "member.html", member=..., payments=...)


# GET /treasurer: treasurer.html with members=database.all_members(db). Only for the treasurer.
#
# POST /treasurer/fines: record a fine for `member_id` (int) of `amount` (int), with database.add_fine
#     and today's date. Only for the treasurer, only with a good csrf word. 404 for no such member,
#     422 for an amount below 1. Then back to /treasurer with 303.
