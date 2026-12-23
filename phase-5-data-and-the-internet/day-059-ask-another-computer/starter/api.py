"""Use Umoja's book through its API. Start server.py in a second terminal first."""

import sys
from collections import Counter
from typing import Any

import requests


def get_json(url: str, params: dict[str, Any] | None = None) -> Any:
    """Send a GET request, with `params` as the query, and return the JSON answer as Python data.

    Raises requests.HTTPError when the status is 400 or more.
    """


def member_names(server: str) -> dict[int, str]:
    """Return every member's name by id, from the address /members of `server`."""


def all_payments(server: str, kind: str | None = None) -> list[dict[str, Any]]:
    """Return the payments of all pages in one list: only those of one kind, or every kind when it's None."""


def send_payment(server: str, payment: dict[str, Any]) -> int:
    """POST one payment as JSON to /payments, and return the new payment's id.

    Raises ValueError with the server's own explanation when it answers 400, and requests.HTTPError for other failures.
    """


def main() -> None:
    server = sys.argv[1] if len(sys.argv) > 1 else "http://127.0.0.1:8059"
    try:
        names = member_names(server)
    except requests.ConnectionError:
        sys.exit(f"Nobody answers at {server}. Is server.py running in another terminal?")
    print(f"Payments in the book: {len(all_payments(server))}")
    fines: Counter[int] = Counter()
    for payment in all_payments(server, "fine"):
        fines[payment["member"]] += payment["amount"]
    for member, total in fines.most_common():
        print(f"  {names[member]:<18} KES {total:>4,}")
    new = {"member": 5, "paid_on": "2027-01-09", "kind": "contribution", "amount": 500}
    print(f"Saved as number {send_payment(server, new)}")
    try:
        send_payment(server, {**new, "amount": -500})
    except ValueError as error:
        print(f"Refused: {error}")


if __name__ == "__main__":
    main()
