"""Asking M-Pesa to ask a member for money. The answer to "did they pay?" comes later, in a callback."""

import requests


class MpesaError(Exception):
    """M-Pesa couldn't be reached, or refused to ask the member."""


def ask_for_payment(mpesa_url: str, phone: str, amount: int, callback_url: str) -> str:
    """Make a payment question appear on the phone 07... or 01.... Returns the CheckoutRequestID of this question.

    Raises MpesaError when M-Pesa can't be reached or says no.
    """
    question = {
        "Amount": amount,
        "PhoneNumber": "254" + phone[1:],
        "CallBackURL": callback_url,
        "AccountReference": "UMOJA",
        "TransactionDesc": "Contribution",
    }
    try:
        response = requests.post(f"{mpesa_url}/mpesa/stkpush/v1/processrequest", json=question, timeout=10)
        response.raise_for_status()
        answer = response.json()
    except requests.RequestException as error:
        raise MpesaError("M-Pesa can't be reached right now.") from error
    if str(answer.get("ResponseCode")) != "0":
        raise MpesaError("M-Pesa refused the request.")
    return answer["CheckoutRequestID"]
