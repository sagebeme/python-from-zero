"""Umoja's website: pages for people."""

import book
from fastapi import FastAPI, HTTPException, Request
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

app = FastAPI(title="Umoja Savings Group")
app.mount("/static", StaticFiles(directory="static"), name="static")
templates = Jinja2Templates(directory="templates")


def kes(amount: int) -> str:
    """Show an amount the way we write it: 12500 becomes "KES 12,500"."""


templates.env.filters["kes"] = kes


# GET / shows members.html. It needs `members` (book.MEMBERS) and `total` (all savings added up).

# GET /members/{number} shows member.html. It needs `member`. 404 when there's no such member.
