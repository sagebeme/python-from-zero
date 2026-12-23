"""Ready to use: Umoja's book as an API, on your own computer only. Start it in a second terminal, stop it with Ctrl+C.

    python course.py run 59 server.py

GET  /members                                 [{"id": 1, "name": "Atieno Odhiambo"}, ...]
GET  /payments?kind=fine&member=4&page=1      {"payments": [...], "page": 1, "next": 2}   next is null on the last page
POST /payments   with a JSON body             201 {"id": 79}, or 400 {"error": "what's wrong"}

New payments are forgotten when the server stops.
"""

import csv
import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from typing import Any
from urllib.parse import parse_qs, urlsplit

PORT = 8059
PAGE_SIZE = 20


def read(path: str) -> list[dict[str, str]]:
    with open(path, encoding="utf-8", newline="") as file:
        return list(csv.DictReader(file))


class Book:
    """The members and the payments, in memory."""

    def __init__(self) -> None:
        people = read("members.csv")
        ids = {row["phone"]: number for number, row in enumerate(people, start=1)}
        self.members = [{"id": ids[row["phone"]], "name": row["name"]} for row in people]
        self.payments: list[dict[str, Any]] = [
            {
                "id": number,
                "member": ids[row["phone"]],
                "paid_on": row["paid_on"],
                "kind": row["kind"],
                "amount": int(row["amount"]),
            }
            for number, row in enumerate(read("payments.csv"), start=1)
        ]

    def page(self, query: dict[str, str]) -> dict[str, Any]:
        """One page of the payments that fit the query."""
        found = self.payments
        if "kind" in query:
            found = [p for p in found if p["kind"] == query["kind"]]
        if "member" in query:
            found = [p for p in found if str(p["member"]) == query["member"]]
        number = int(query.get("page", "1"))
        end = number * PAGE_SIZE
        return {
            "payments": found[end - PAGE_SIZE : end],
            "page": number,
            "next": number + 1 if end < len(found) else None,
        }

    def add(self, new: dict[str, Any]) -> int:
        """Add a payment and return its id. Raises ValueError when something's wrong with it."""
        if new.get("member") not in [m["id"] for m in self.members]:
            raise ValueError("no such member")
        if type(new.get("amount")) is not int or new["amount"] <= 0:
            raise ValueError("amount must be a whole number above 0")
        if not new.get("kind") or not new.get("paid_on"):
            raise ValueError("kind and paid_on are needed")
        number = len(self.payments) + 1
        self.payments.append({"id": number, **{name: new[name] for name in ("member", "paid_on", "kind", "amount")}})
        return number


class Api(BaseHTTPRequestHandler):
    book: Book

    def reply(self, status: int, data: object) -> None:
        body = json.dumps(data).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self) -> None:
        parts = urlsplit(self.path)
        if parts.path == "/members":
            self.reply(200, self.book.members)
        elif parts.path == "/payments":
            self.reply(200, self.book.page({name: values[-1] for name, values in parse_qs(parts.query).items()}))
        else:
            self.reply(404, {"error": "not found"})

    def do_POST(self) -> None:
        body = self.rfile.read(int(self.headers.get("Content-Length", 0)))
        if self.path != "/payments":
            self.reply(404, {"error": "not found"})
            return
        try:
            self.reply(201, {"id": self.book.add(json.loads(body))})
        except json.JSONDecodeError:
            self.reply(400, {"error": "the body isn't JSON"})
        except ValueError as error:
            self.reply(400, {"error": str(error)})


def make_server(port: int = PORT) -> ThreadingHTTPServer:
    """Return a server for this computer only. Port 0 means: any port that's free."""
    return ThreadingHTTPServer(("127.0.0.1", port), type("ApiWithBook", (Api,), {"book": Book()}))


if __name__ == "__main__":
    with make_server() as server:
        print(f"Open http://127.0.0.1:{PORT}/members in your browser. Ctrl+C stops the server.")
        try:
            server.serve_forever()
        except KeyboardInterrupt:
            print("Stopped.")
