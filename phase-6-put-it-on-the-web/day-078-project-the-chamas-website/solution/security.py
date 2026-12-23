"""Who's asking, what they may do, and whether the form really came from us."""

import hmac
import secrets
import sqlite3
from typing import Annotated

import database
from fastapi import Depends, Form, HTTPException, Request

Database = Annotated[sqlite3.Connection, Depends(database.get_db)]


def current_member(request: Request, db: Database) -> sqlite3.Row:
    """The member who is logged in (id, name, phone, role). Anybody else is sent to /login."""
    member = database.find_member(db, request.session.get("member_id", 0))
    if member is None or member["role"] is None:
        raise HTTPException(status_code=303, headers={"Location": "/login"})
    return member


Member = Annotated[sqlite3.Row, Depends(current_member)]


def current_treasurer(member: Member) -> sqlite3.Row:
    """The member who is logged in, when they're the treasurer. For other members: 403."""
    if member["role"] != "treasurer":
        raise HTTPException(status_code=403, detail="Only the treasurer may do this.")
    return member


Treasurer = Annotated[sqlite3.Row, Depends(current_treasurer)]


def csrf_token(request: Request) -> str:
    """The secret word of this visit, for the hidden box in our forms. Made on first use and kept in the session."""
    if "csrf" not in request.session:
        request.session["csrf"] = secrets.token_urlsafe()
    return request.session["csrf"]


def check_csrf(request: Request, csrf: Annotated[str, Form()] = "") -> None:
    """Refuse a form whose hidden box doesn't hold this visit's secret word: 403."""
    expected = request.session.get("csrf", "")
    if not expected or not hmac.compare_digest(csrf.encode(), expected.encode()):
        raise HTTPException(status_code=403, detail="This form is too old, or not ours. Go back and try again.")
