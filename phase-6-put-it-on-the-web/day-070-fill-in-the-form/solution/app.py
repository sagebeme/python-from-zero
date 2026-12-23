"""Umoja's website: a form to add a member."""

from typing import Annotated

import book
from checks import find_mistakes
from fastapi import FastAPI, Form, Request
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

app = FastAPI(title="Umoja Savings Group")
app.mount("/static", StaticFiles(directory="static"), name="static")
templates = Jinja2Templates(directory="templates")


@app.get("/", response_class=HTMLResponse)
def home(request: Request):
    """The list of members."""
    return templates.TemplateResponse(request, "members.html", {"members": book.MEMBERS})


@app.get("/join", response_class=HTMLResponse)
def empty_form(request: Request):
    """The form, with nothing typed and no mistakes."""
    return templates.TemplateResponse(request, "join.html", {"name": "", "phone": "", "mistakes": {}})


@app.post("/join", response_class=HTMLResponse)
def join(request: Request, name: Annotated[str, Form()] = "", phone: Annotated[str, Form()] = ""):
    """Add a member, or show the form again with what's wrong."""
    mistakes = find_mistakes(name, phone, [member["phone"] for member in book.MEMBERS])
    if mistakes:
        typed = {"name": name, "phone": phone, "mistakes": mistakes}
        return templates.TemplateResponse(request, "join.html", typed, status_code=422)
    book.MEMBERS.append({"name": name.strip(), "phone": phone.strip()})
    return RedirectResponse("/", status_code=303)
