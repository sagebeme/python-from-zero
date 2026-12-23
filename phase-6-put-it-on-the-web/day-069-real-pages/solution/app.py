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
    return f"KES {amount:,}"


templates.env.filters["kes"] = kes


@app.get("/", response_class=HTMLResponse)
def home(request: Request):
    """The list of members."""
    total = sum(member["savings"] for member in book.MEMBERS)
    return templates.TemplateResponse(request, "members.html", {"members": book.MEMBERS, "total": total})


@app.get("/members/{number}", response_class=HTMLResponse)
def member(request: Request, number: int):
    """One member's own page."""
    for member in book.MEMBERS:
        if member["number"] == number:
            return templates.TemplateResponse(request, "member.html", {"member": member})
    raise HTTPException(status_code=404, detail="There is no member with that number.")
