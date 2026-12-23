"""A pretend M-Pesa for lessons. It moves no money and never leaves this computer.

    python course.py run 76 pretend_mpesa.py

It answers on http://127.0.0.1:8001. When the website asks for a payment, this window is the member's phone:
you choose what they do, and the pretend M-Pesa sends the website a callback, shaped like the real one.
"""

import json
import queue
import random
import secrets
import string
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from threading import Thread

import requests

PATH = "/mpesa/stkpush/v1/processrequest"
CHOICES = "[p]ay, [t]wice: pay, but the callback comes two times, [w]rong amount, [c]ancel"


def paid_callback(checkout_id: str, amount: int, phone: str, receipt: str) -> dict:
    """The callback for money that came in. The items come in no fixed order, as with the real one."""
    items = [
        {"Name": "Amount", "Value": amount},
        {"Name": "MpesaReceiptNumber", "Value": receipt},
        {"Name": "Balance"},
        {"Name": "TransactionDate", "Value": 20270109134100},
        {"Name": "PhoneNumber", "Value": int(phone)},
    ]
    random.shuffle(items)
    return {
        "Body": {
            "stkCallback": {
                "MerchantRequestID": "pretend-merchant",
                "CheckoutRequestID": checkout_id,
                "ResultCode": 0,
                "ResultDesc": "The service request is processed successfully.",
                "CallbackMetadata": {"Item": items},
            }
        }
    }


def failed_callback(checkout_id: str, code: int = 1032, words: str = "Request cancelled by user") -> dict:
    """The callback when nothing was paid. There's no CallbackMetadata in it at all."""
    return {
        "Body": {
            "stkCallback": {
                "MerchantRequestID": "pretend-merchant",
                "CheckoutRequestID": checkout_id,
                "ResultCode": code,
                "ResultDesc": words,
            }
        }
    }


def callbacks_for(choice: str, question: dict) -> list[dict]:
    """The callbacks the website gets when the member does `choice`: one of the letters p, t, w, c."""
    checkout_id = question["CheckoutRequestID"]
    if choice == "c":
        return [failed_callback(checkout_id)]
    amount = question["Amount"] - 1 if choice == "w" else question["Amount"]
    receipt = "".join(random.choices(string.ascii_uppercase + string.digits, k=10))
    callback = paid_callback(checkout_id, amount, question["PhoneNumber"], receipt)
    return [callback, callback] if choice == "t" else [callback]


class PretendMpesa:
    """The server. `questions` is a queue: the payment questions that nobody has answered yet."""

    def __init__(self, port: int = 8001) -> None:
        self.questions: queue.Queue[dict] = queue.Queue()
        questions = self.questions

        class Handler(BaseHTTPRequestHandler):
            def do_POST(self) -> None:
                question = json.loads(self.rfile.read(int(self.headers["Content-Length"])))
                question["CheckoutRequestID"] = f"ws_CO_{secrets.token_hex(8)}"
                good = self.path == PATH and isinstance(question["Amount"], int) and question["Amount"] > 0
                if good:
                    questions.put(question)
                    self.answer(200, {"ResponseCode": "0", "CheckoutRequestID": question["CheckoutRequestID"]})
                else:
                    self.answer(400, {"errorMessage": "Bad Request"})

            def answer(self, status: int, body: dict) -> None:
                data = json.dumps(body).encode()
                self.send_response(status)
                self.send_header("Content-Type", "application/json")
                self.send_header("Content-Length", str(len(data)))
                self.end_headers()
                self.wfile.write(data)

            def log_message(self, *args: object) -> None:
                """Say nothing for each request."""

        self.server = ThreadingHTTPServer(("127.0.0.1", port), Handler)
        self.url = f"http://127.0.0.1:{self.server.server_port}"
        Thread(target=self.server.serve_forever, daemon=True).start()

    def close(self) -> None:
        self.server.shutdown()
        self.server.server_close()


def main() -> None:
    pretend = PretendMpesa()
    print(f"The pretend M-Pesa is waiting at {pretend.url}. Ctrl+C stops it.")
    while True:
        try:
            question = pretend.questions.get(timeout=1)  # with a timeout, Ctrl+C works on Windows too
        except queue.Empty:
            continue
        print(f"\nPhone {question['PhoneNumber']}: pay KES {question['Amount']:,} to Umoja?")
        choice = ""
        while choice not in ("p", "t", "w", "c"):
            choice = input(f"{CHOICES}\n> ").strip().lower()[:1]
        for callback in callbacks_for(choice, question):
            try:
                answer = requests.post(question["CallBackURL"], json=callback, timeout=10)
                print(f"Callback sent. The website answered {answer.status_code}: {answer.text}")
            except requests.RequestException:
                print("The website didn't answer. Is it running?")


if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        print()
