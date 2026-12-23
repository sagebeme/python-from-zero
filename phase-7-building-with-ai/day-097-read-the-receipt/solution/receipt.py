"""Read a photo of a receipt with a model that can see, and check its sums in code."""

import base64
import mimetypes
import os
import sys
from pathlib import Path

from openai import OpenAI
from pydantic import BaseModel, Field, ValidationError

PROMPT = (
    "Read this receipt. Copy the numbers exactly as they are printed, even if they look wrong. Prices are in whole "
    "Kenyan shillings. Reply with JSON only."
)


class Item(BaseModel):
    """One line of the receipt: 2 x Sugar at 180 each makes an amount of 360."""

    name: str
    quantity: int = Field(gt=0)
    unit_price: int = Field(ge=0)
    amount: int = Field(ge=0)


class Receipt(BaseModel):
    """What we want to know about a receipt."""

    shop: str
    date: str
    items: list[Item]
    total: int = Field(ge=0)


def data_url(path: str) -> str:
    """Return the picture as text: "data:image/jpeg;base64," and then the file's bytes in base64.

    For a PNG picture it begins with "data:image/png;base64,".

    Raises ValueError if the file's name doesn't end like a PNG or JPEG picture.
    """
    kind, _ = mimetypes.guess_type(path)
    if kind not in ("image/png", "image/jpeg"):
        raise ValueError(f"{path} isn't a PNG or JPEG picture.")
    return f"data:{kind};base64,{base64.b64encode(Path(path).read_bytes()).decode('ascii')}"


def picture_message(text: str, url: str) -> dict:
    """Return a user message with two parts: the text, and the picture.

    The content is a list: {"type": "text", "text": ...} and {"type": "image_url", "image_url": {"url": ...}}.
    """
    return {
        "role": "user",
        "content": [{"type": "text", "text": text}, {"type": "image_url", "image_url": {"url": url}}],
    }


def read_receipt(client: OpenAI, model: str, path: str) -> Receipt:
    """Send the picture and return what the model read. Raises ValidationError if the reply doesn't fit Receipt."""
    answer = client.chat.completions.create(
        model=model,
        temperature=0,
        messages=[picture_message(PROMPT, data_url(path))],
        response_format={
            "type": "json_schema",
            "json_schema": {"name": "receipt", "schema": Receipt.model_json_schema()},
        },
    )
    return Receipt.model_validate_json(answer.choices[0].message.content or "")


def problems(receipt: Receipt) -> list[str]:
    """Return what doesn't add up, in this order. An empty list means that all the sums are right.

    No items at all:           "There are no items."  (and nothing else)
    For each wrong line:       "Bread: 4 x 70 is 280, not 230."
    If the amounts don't make the total:  "The items add up to 1005, but the total says 1055."
    """
    if not receipt.items:
        return ["There are no items."]
    found = []
    for item in receipt.items:
        right = item.quantity * item.unit_price
        if right != item.amount:
            found.append(f"{item.name}: {item.quantity} x {item.unit_price} is {right}, not {item.amount}.")
    added = sum(item.amount for item in receipt.items)
    if added != receipt.total:
        found.append(f"The items add up to {added}, but the total says {receipt.total}.")
    return found


def main() -> None:
    """Read the receipt named on the command line, or receipt.jpg."""
    client = OpenAI(base_url=os.environ["AI_BASE_URL"], api_key=os.environ["AI_API_KEY"])
    path = sys.argv[1] if len(sys.argv) > 1 else "receipt.jpg"
    try:
        receipt = read_receipt(client, os.environ["AI_MODEL"], path)
    except ValidationError as error:
        sys.exit(f"The model's reply can't be used. Type it in by hand.\n{error}")
    print(f"{receipt.shop}, {receipt.date}")
    for item in receipt.items:
        print(f"  {item.quantity} x {item.name:20} {item.amount:>6,}")
    print(f"  {'Total':24} {receipt.total:>6,}")
    found = problems(receipt)
    print("\n".join(["A person must look at this:", *found]) if found else "The sums are right.")


if __name__ == "__main__":
    main()
