"""Umoja's website, with a database behind it."""

import sqlite3
from typing import Annotated

import database
from checks import find_mistakes
from fastapi import Depends, FastAPI, Form, HTTPException, Request
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

database.create_if_missing(database.DATABASE)

app = FastAPI(title="Umoja Savings Group")
app.mount("/static", StaticFiles(directory="static"), name="static")
templates = Jinja2Templates(directory="templates")
templates.env.filters["kes"] = lambda amount: f"KES {amount:,}"

Database = Annotated[sqlite3.Connection, Depends(database.get_db)]


@app.get("/", response_class=HTMLResponse)
def home(request: Request, db: Database):
    """The list of members and their savings."""
    return templates.TemplateResponse(request, "members.html", {"members": database.all_members(db)})


@app.get("/members/{member_id}", response_class=HTMLResponse)
def member(request: Request, member_id: int, db: Database):
    """One member and their payments."""
    found = database.find_member(db, member_id)
    if found is None:
        raise HTTPException(status_code=404, detail="There is no member with that number.")
    payments = database.payments_of(db, member_id)
    return templates.TemplateResponse(request, "member.html", {"member": found, "payments": payments})


@app.get("/join", response_class=HTMLResponse)
def empty_form(request: Request):
    """The form, with nothing typed and no mistakes."""
    return templates.TemplateResponse(request, "join.html", {"name": "", "phone": "", "mistakes": {}})


@app.post("/join", response_class=HTMLResponse)
def join(request: Request, db: Database, name: Annotated[str, Form()] = "", phone: Annotated[str, Form()] = ""):
    """Save a new member, or show the form again with what's wrong."""
    mistakes = find_mistakes(name, phone)
    if not mistakes:
        try:
            database.add_member(db, name.strip(), phone.strip())
            return RedirectResponse("/", status_code=303)
        except sqlite3.IntegrityError:
            mistakes["phone"] = "We already have a member with this number."
    typed = {"name": name, "phone": phone, "mistakes": mistakes}
    return templates.TemplateResponse(request, "join.html", typed, status_code=422)
