"""Umoja's website. This file only puts the parts together."""

import logging
import os

import database
import login
import savings
import treasurer
from fastapi import FastAPI, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import RedirectResponse, Response
from fastapi.staticfiles import StaticFiles
from pages import page
from settings import read_settings
from starlette.exceptions import HTTPException
from starlette.middleware.sessions import SessionMiddleware

logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(name)s: %(message)s")

settings = read_settings(os.environ)
database.DATABASE = settings.database
database.create_if_missing(settings.database)

app = FastAPI(title="Umoja Savings Group", openapi_url=None if settings.https else "/openapi.json")
app.state.settings = settings  # a place FastAPI gives us: a route finds it as request.app.state.settings
app.mount("/static", StaticFiles(directory="static"), name="static")
app.add_middleware(SessionMiddleware, secret_key=settings.secret_key, https_only=settings.https)

# Each of these modules has a `router`: a small collection of routes. Here they join the app.
app.include_router(login.router)
app.include_router(savings.router)
app.include_router(treasurer.router)


# These two run when a route raises the error named in the brackets: people get a page instead of JSON.
@app.exception_handler(HTTPException)
def show_error(request: Request, error: HTTPException) -> Response:
    """A page for 403, 404 and so on. A 303 (please log in) is still a redirect."""
    if error.status_code == 303 and error.headers:
        return RedirectResponse(error.headers["Location"], status_code=303)
    return page(request, "error.html", error.status_code, message=error.detail)


@app.exception_handler(RequestValidationError)
def show_wrong_request(request: Request, error: RequestValidationError) -> Response:
    """A page for an address or a form we can't read, like /members/abc."""
    return page(request, "error.html", 422, message="We can't read that address or form.")
