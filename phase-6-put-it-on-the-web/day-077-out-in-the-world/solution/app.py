"""Umoja's website, ready to leave the laptop: a health page, and no docs page for strangers."""

import os
import sqlite3
from typing import Annotated

import database
from fastapi import Depends, FastAPI, Request
from fastapi.responses import HTMLResponse, JSONResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from settings import read_settings

settings = read_settings(os.environ)
database.DATABASE = settings.database
database.create_if_missing(settings.database)

app = FastAPI(title="Umoja Savings Group", openapi_url=None if settings.https else "/openapi.json")
app.mount("/static", StaticFiles(directory="static"), name="static")
templates = Jinja2Templates(directory="templates")

Database = Annotated[sqlite3.Connection, Depends(database.get_db)]


@app.get("/", response_class=HTMLResponse)
def home(request: Request, db: Database):
    """The page for visitors."""
    return templates.TemplateResponse(request, "home.html", {"count": database.count_members(db)})


@app.get("/health")
def health(db: Database) -> JSONResponse:
    """For the host: is the app alive, and does its database answer? Nothing private in here."""
    try:
        database.count_members(db)
    except sqlite3.Error:
        return JSONResponse({"status": "no database"}, status_code=503)
    return JSONResponse({"status": "ok"})
