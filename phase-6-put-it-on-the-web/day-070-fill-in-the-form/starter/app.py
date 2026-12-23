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


# POST /join receives `name` and `phone` from the form.
# Mistakes: show join.html again with what was typed and the mistakes, status 422.
# No mistakes: add the member to book.MEMBERS (without spaces around), and send the browser to / with status 303.
