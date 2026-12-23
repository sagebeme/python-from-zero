"""What a member sees and does: their own savings, and paying by M-Pesa."""

import logging

from fastapi import APIRouter

log = logging.getLogger("umoja")
router = APIRouter()
ACCEPTED = {"ResultCode": 0, "ResultDesc": "Accepted"}

# The routes start with @router instead of @app: @router.get("/")

# GET /                          The member's own page: member.html, with
#                                me (who's logged in), member (whose page), savings, payments, asked, mistake=""
#                                (database.savings_of, payments_of and requests_of give the middle three)
#
# GET /members/{member_id}       The same page for one member. Somebody else's: only for the treasurer, else 403,
#                                "This page belongs to another member." No such member: 404,
#                                "There is no member with that number."
#
# POST /pay                      `amount` (int, 1 to 250000) from the form, and a good csrf word. The one who
#                                pays is the one who's logged in: never take that from the form.
#                                ask_for_payment, save_request, then to / with 303. On an MpesaError: member.html
#                                again, status 502, mistake=f"{error} Nothing was paid."
#                                The settings are in request.app.state.settings.
#
# POST /mpesa/callback/{secret}  As on Day 76. No login and no csrf word: M-Pesa has neither.
