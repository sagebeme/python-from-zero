"""What only the treasurer does: see everybody, and write payments in the book."""

from datetime import date

from fastapi import APIRouter

KINDS = ("contribution", "fine", "welfare", "joining", "repayment")

router = APIRouter()


def find_mistakes(paid_on: str, amount: str, kind: str, code: str, today: date) -> dict[str, str]:
    """Check what the treasurer typed. All of it is still text. Return a message for each field with a mistake:

    paid_on   "Please choose a date."                    not a date like 2026-12-12
              "That day hasn't come yet."                after `today`
    amount    "Type whole shillings, 1 or more."
    kind      "Please choose what it's for."             not one of KINDS
    code      "An M-Pesa code has 10 capital letters and digits."     but empty is fine: that's cash
    """


# GET /treasurer              treasurer.html, with me, members (database.all_members), to_check
#                             (database.requests_to_check), kinds=KINDS, typed={} and mistakes={}.
#
# POST /treasurer/payments    From the form: member_id (int), paid_on, amount, kind, code (text, "" when left out).
#                             Only with a good csrf word. No such member: 404.
#                             Mistakes: the same page, status 422, with typed={"paid_on": ..., ...} and mistakes.
#                             A code that's in the book already: a mistake too,
#                             "This M-Pesa code is in the book already."
#                             Else database.add_payment (None for an empty code), and to /treasurer with 303.
# Both only for the treasurer.
