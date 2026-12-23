"""Filling in templates. Every module that shows a page uses page()."""

from fastapi import Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from security import csrf_token

templates = Jinja2Templates(directory="templates")
templates.env.filters["kes"] = lambda amount: f"KES {amount:,}"


def page(request: Request, name: str, status_code: int = 200, **context) -> HTMLResponse:
    """Fill in a template with `context`. Every page also gets `csrf`, for its forms.

    Pass me=member on pages for somebody who's logged in: base.html then shows the menu.
    """
    return templates.TemplateResponse(request, name, {"csrf": csrf_token(request), **context}, status_code=status_code)
