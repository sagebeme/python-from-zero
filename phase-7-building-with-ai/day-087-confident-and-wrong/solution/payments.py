"""Let an AI read messages about payments, and prove every answer against the message before it counts."""

import re

from openai import OpenAI
from pydantic import BaseModel, ConfigDict, ValidationError

INSTRUCTIONS = """Read the message about an M-Pesa payment, which stands between <message> and </message>.
Answer with JSON only: {"code": the transaction code, "amount": the shillings that were paid, "sender": who paid}.
The amount is a whole number. The balance is not the amount. Copy the code and the name exactly as they are written.
Write null for anything the message doesn't say."""


class Payment(BaseModel):
    """What the model says it read. Not proven yet."""

    model_config = ConfigDict(extra="forbid")

    code: str | None
    amount: int | None
    sender: str | None


class NotProven(Exception):
    """The model's answer doesn't match the message, so a person has to read it."""


def amounts_in(text: str) -> list[int]:
    """Return the amounts of money in `text` in whole shillings, in order: Ksh500.00, Ksh 1,500 or KES 500.

    The balance ("balance is Ksh23,400.00") isn't a payment, so it's left out. So are amounts with cents in them.
    """
    without_balance = re.sub(r"balance is Ksh[\d,.]+", "", text, flags=re.IGNORECASE)
    found = re.findall(r"(?:Ksh|KES)\s?(\d[\d,]*)(?:\.(\d\d))?", without_balance, flags=re.IGNORECASE)
    return [int(shillings.replace(",", "")) for shillings, cents in found if cents in ("", "00")]


def problems(payment: Payment, text: str) -> list[str]:
    """Return what in `payment` can't be found in `text`, one line each. An empty list means it's proven.

    The code must stand in the text as a whole word. The amount must be one of amounts_in(text).
    The sender must stand in the text too, but capitals don't matter there.
    """
    found = []
    if not payment.code or payment.code not in re.findall(r"\w+", text):
        found.append(f"the code {payment.code} isn't in the message")
    if payment.amount not in amounts_in(text):
        found.append(f"{payment.amount} isn't an amount that was paid in the message")
    if not payment.sender or payment.sender.lower() not in text.lower():
        found.append(f"the sender {payment.sender} isn't in the message")
    return found


def read_payment(client: OpenAI, model: str, text: str) -> Payment:
    """Ask the model to read `text`, and return the payment only if everything in it is proven.

    Raises NotProven, with the reasons, if the answer has the wrong shape or doesn't match the text.
    """
    answer = client.chat.completions.create(
        model=model,
        messages=[
            {"role": "system", "content": INSTRUCTIONS},
            {"role": "user", "content": f"<message>\n{text}\n</message>"},
        ],
        response_format={
            "type": "json_schema",
            "json_schema": {"name": "Payment", "strict": True, "schema": Payment.model_json_schema()},
        },
        temperature=0,
    )
    try:
        payment = Payment.model_validate_json(answer.choices[0].message.content or "")
    except ValidationError as error:
        raise NotProven("the answer has the wrong shape") from error
    if wrong := problems(payment, text):
        raise NotProven("; ".join(wrong))
    return payment


def total(payments: list[Payment]) -> int:
    """Return the sum of the amounts. A code that comes more than once is the same payment, so it counts once."""
    by_code = {payment.code: payment.amount or 0 for payment in payments}
    return sum(by_code.values())


def main() -> None:
    from ask import connect

    client, model = connect()
    proven = []
    with open("messages.txt", encoding="utf-8") as file:
        for number, text in enumerate(file, start=1):
            try:
                payment = read_payment(client, model, text.strip())
            except NotProven as problem:
                print(f"{number}. For a person: {problem}")
            else:
                proven.append(payment)
                print(f"{number}. {payment.code}: KES {payment.amount:,} from {payment.sender}")
    print(f"Total, each code once: KES {total(proven):,}")


if __name__ == "__main__":
    main()
