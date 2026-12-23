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

# With settings.https, there must be no docs: openapi_url=None switches off /openapi.json, /docs and /redoc.
app = FastAPI(title="Umoja Savings Group")
app.mount("/static", StaticFiles(directory="static"), name="static")
templates = Jinja2Templates(directory="templates")

Database = Annotated[sqlite3.Connection, Depends(database.get_db)]


@app.get("/", response_class=HTMLResponse)
def home(request: Request, db: Database):
    """The page for visitors."""
    return templates.TemplateResponse(request, "home.html", {"count": database.count_members(db)})


# GET /health: ask the database something small (database.count_members).
# It answers:         {"status": "ok"}, 200
# sqlite3.Error:      {"status": "no database"}, 503. Use JSONResponse(..., status_code=503)
