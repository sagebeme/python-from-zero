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
    if member["role"] != "treasurer" and member["id"] != member_id:
        raise HTTPException(status_code=403, detail="This page belongs to another member.")
    wanted = database.find_member(db, member_id)
    if wanted is None:
        raise HTTPException(status_code=404, detail="There is no member with that number.")
    return page(request, "member.html", member=wanted, payments=database.payments_of(db, member_id))


@app.get("/treasurer", response_class=HTMLResponse)
def treasurer_page(request: Request, treasurer: Treasurer, db: Database):
    """All members and their savings, and a form for fines."""
    return page(request, "treasurer.html", members=database.all_members(db))


@app.post("/treasurer/fines", dependencies=[Depends(check_csrf)])
def fine(
    treasurer: Treasurer, db: Database, member_id: Annotated[int, Form()], amount: Annotated[int, Form(gt=0)]
) -> RedirectResponse:
    """Record a fine that was paid today."""
    if database.find_member(db, member_id) is None:
        raise HTTPException(status_code=404, detail="There is no member with that number.")
    database.add_fine(db, member_id, amount, date.today().isoformat())
    return RedirectResponse("/treasurer", status_code=303)
