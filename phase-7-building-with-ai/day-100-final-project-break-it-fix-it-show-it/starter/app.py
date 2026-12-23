"""The assistant's website. Ready-made: it's Phase 6 in short form. Start it with: python course.py serve 100"""

import os
import secrets
from functools import lru_cache
from typing import Annotated

from assistant import Assistant
from fastapi import Depends, FastAPI, Form, HTTPException, Request
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.templating import Jinja2Templates
from limits import Budget
from members import MEMBERS, log_in
from openai import OpenAI
from page import to_html
from search import build_index, load_rules
from starlette.middleware.sessions import SessionMiddleware

app = FastAPI(title="The Umoja Assistant")
# Without APP_SECRET, a new secret is made at each start, and everybody has to log in again.
app.add_middleware(
    SessionMiddleware, secret_key=os.environ.get("APP_SECRET") or secrets.token_hex(32), same_site="strict"
)
templates = Jinja2Templates("templates")
budgets: dict[str, Budget] = {}  # one for each phone number, until the program stops


@lru_cache
def get_assistant() -> Assistant:
    """Make the assistant when it's first needed, and keep it."""
    client = OpenAI(base_url=os.environ["AI_BASE_URL"], api_key=os.environ["AI_API_KEY"], timeout=60)
    index = build_index(client, os.environ["AI_EMBED_MODEL"], load_rules())
    return Assistant(client, os.environ["AI_MODEL"], index)


def show(request: Request, status: int = 200, **values) -> HTMLResponse:
    """Return the page, with a token against forged forms (Day 74)."""
    request.session.setdefault("token", secrets.token_hex(16))
    values["member"] = MEMBERS.get(request.session.get("phone", ""))
    values["token"] = request.session["token"]
    return templates.TemplateResponse(request, "page.html", values, status_code=status)


def check_token(request: Request, token: Annotated[str, Form()] = "") -> None:
    """Refuse a form that didn't come from our own page."""
    if not secrets.compare_digest(token.encode(), request.session.get("token", "").encode()) or not token:
        raise HTTPException(403, "Please open the page again.")


@app.get("/")
def home(request: Request) -> HTMLResponse:
    """Show the login form, or the question form for a member who's logged in."""
    return show(request)


@app.post("/login", dependencies=[Depends(check_token)])
def login(request: Request, phone: Annotated[str, Form()], code: Annotated[str, Form()]):
    """Log a member in."""
    member = log_in(phone.strip(), code.strip())
    if not member:
        return show(request, 401, error="That phone number and code don't fit together.")
    request.session.clear()
    request.session["phone"] = member.phone
    return RedirectResponse("/", 303)


@app.post("/logout", dependencies=[Depends(check_token)])
def logout(request: Request):
    """Log out."""
    request.session.clear()
    return RedirectResponse("/", 303)


@app.post("/ask", dependencies=[Depends(check_token)])
def ask(
    request: Request,
    question: Annotated[str, Form(min_length=1, max_length=300)],
    assistant: Annotated[Assistant, Depends(get_assistant)],
) -> HTMLResponse:
    """Answer a question of the member who's logged in. Who that is comes from the session, never from the form."""
    member = MEMBERS.get(request.session.get("phone", ""))
    if not member:
        raise HTTPException(401, "Please log in first.")
    reply = assistant.ask(member, question, budgets.setdefault(member.phone, Budget()))
    print(f"question answered: why={reply.why or 'fine'} tokens so far={budgets[member.phone].used}")
    return show(request, question=question, answer=to_html(reply.text), sources=reply.sources)
