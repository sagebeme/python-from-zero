"""Umoja's website: no secrets in the code, and none in the log."""

import logging
import os
from typing import Annotated

import database
from fastapi import Depends, FastAPI, Form, Request
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from passwords import NOBODY, check_password
from security import Database, Member, check_csrf, csrf_token
from settings import read_settings
from starlette.middleware.sessions import SessionMiddleware

logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(name)s: %(message)s")
log = logging.getLogger("umoja")

# Read the settings from os.environ. Then use them in the next lines, instead of the four fixed values.
settings = None
database.DATABASE = "umoja.db"
database.create_if_missing("umoja.db")

app = FastAPI(title="Umoja Savings Group")
app.mount("/static", StaticFiles(directory="static"), name="static")
app.add_middleware(SessionMiddleware, secret_key="not-a-secret-because-it-is-in-the-code", https_only=False)
templates = Jinja2Templates(directory="templates")
templates.env.filters["kes"] = lambda amount: f"KES {amount:,}"


def page(request: Request, name: str, status_code: int = 200, **context) -> HTMLResponse:
    """Fill in a template. Every page also gets `csrf`, for its forms."""
    return templates.TemplateResponse(request, name, {"csrf": csrf_token(request), **context}, status_code=status_code)


@app.get("/", response_class=HTMLResponse)
def my_page(request: Request, db: Database, member: Member):
    """The page of the member who's logged in."""
    return page(request, "me.html", member=member, savings=database.savings_of(db, member["id"]))


@app.get("/login", response_class=HTMLResponse)
def login_form(request: Request):
    """The empty login form."""
    return page(request, "login.html", phone="", mistake="")


@app.post("/login", response_class=HTMLResponse, dependencies=[Depends(check_csrf)])
def login(request: Request, db: Database, phone: Annotated[str, Form()] = "", password: Annotated[str, Form()] = ""):
    """Log in, or show the form again. Both are written in the log, without anything private."""
    found = database.find_login(db, phone.strip())
    right = check_password(password, found["password_hash"] if found else NOBODY)
    if found and right:
        request.session.clear()
        request.session["member_id"] = found["member_id"]
        # Log at level INFO: member 5 logged in
        return RedirectResponse("/", status_code=303)
    # Log at level WARNING: wrong login for *******105
    return page(request, "login.html", 401, phone=phone, mistake="Wrong phone number or password.")


@app.post("/logout", dependencies=[Depends(check_csrf)])
def logout(request: Request) -> RedirectResponse:
    """Forget who this browser belongs to."""
    request.session.clear()
    return RedirectResponse("/login", status_code=303)
