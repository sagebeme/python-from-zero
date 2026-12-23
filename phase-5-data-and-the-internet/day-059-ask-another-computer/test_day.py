"""Day 59: Ask Another Computer."""

import threading
from urllib.parse import parse_qs, urlsplit

import pytest
import requests


class Server:
    """Today's server.py, running beside the test. `seen` lists the requests: (method, path, query)."""

    def __init__(self, module):
        self.seen = seen = []
        self.server = module.make_server(0)

        class Watched(self.server.RequestHandlerClass):
            def log_message(self, *args):
                parts = urlsplit(self.path)
                seen.append((self.command, parts.path, {k: v[-1] for k, v in parse_qs(parts.query).items()}))

        self.server.RequestHandlerClass = Watched
        self.book = Watched.book
        self.url = f"http://127.0.0.1:{self.server.server_port}"
        self.thread = threading.Thread(target=self.server.serve_forever, kwargs={"poll_interval": 0.02}, daemon=True)
        self.thread.start()

    def close(self):
        self.server.shutdown()
        self.thread.join()
        self.server.server_close()


@pytest.fixture
def server(load):
    running = Server(load("server.py"))
    yield running
    running.close()


@pytest.fixture
def api(server, load):
    return load("api.py")


def test_get_json(api, server):
    assert api.get_json(f"{server.url}/members")[4] == {"id": 5, "name": "Halima Yusuf"}
    answer = api.get_json(f"{server.url}/payments", {"member": 4, "kind": "fine"})
    assert [p["amount"] for p in answer["payments"]] == [50, 50, 50]
    assert server.seen[-1] == ("GET", "/payments", {"member": "4", "kind": "fine"})


def test_get_json_complains_about_a_404(api, server):
    with pytest.raises(requests.HTTPError):
        api.get_json(f"{server.url}/loans")


def test_get_json_has_a_timeout(api, monkeypatch):
    asked = {}

    def get(url, params=None, **options):
        asked.update(options)
        raise requests.Timeout("the test's own timeout")

    monkeypatch.setattr(requests, "get", get)
    with pytest.raises(requests.Timeout):
        api.get_json("http://127.0.0.1/members")
    assert asked.get("timeout"), "without a timeout, your program may wait for ever"


def test_member_names(api, server):
    names = api.member_names(server.url)
    assert len(names) == 12
    assert names[5] == "Halima Yusuf"


def test_all_payments_reads_every_page(api, server):
    payments = api.all_payments(server.url)
    assert [p["id"] for p in payments] == list(range(1, 79)), "all 78 payments should be there, once each"
    assert len(server.seen) == 4, "78 payments in pages of 20 are 4 requests"


def test_all_payments_of_one_kind(api, server):
    payments = api.all_payments(server.url, "welfare")
    assert len(payments) == 35
    assert sum(p["amount"] for p in payments) == 3500


def test_all_payments_when_there_are_none(api, server):
    assert api.all_payments(server.url, "gift") == []


def test_send_payment(api, server):
    payment = {"member": 5, "paid_on": "2027-01-09", "kind": "contribution", "amount": 500}
    assert api.send_payment(server.url, payment) == 79
    assert server.book.payments[-1] == {"id": 79, **payment}


def test_send_payment_passes_on_the_explanation(api, server):
    with pytest.raises(ValueError, match="no such member"):
        api.send_payment(server.url, {"member": 99, "paid_on": "2027-01-09", "kind": "fine", "amount": 50})
    assert len(server.book.payments) == 78


def test_the_program(run, server):
    lines = run("api.py", server.url).ok().lines
    assert lines[0] == "Payments in the book: 78"
    assert lines[1] == "Kevin Mutua        KES  150"
    assert lines[-2:] == ["Saved as number 79", "Refused: amount must be a whole number above 0"]


def test_kata_dry_days(load):
    dry_days = load("kata.py").dry_days
    answer = {
        "latitude": -0.1,
        "daily": {
            "time": ["2027-01-08", "2027-01-09", "2027-01-10", "2027-01-11", "2027-01-12"],
            "precipitation_sum": [7.5, 0.0, None, 1.0, 0.9],
        },
    }
    assert dry_days(answer) == ["2027-01-09", "2027-01-12"]
    assert dry_days(answer, limit=0.5) == ["2027-01-09"]
    assert dry_days({"daily": {"time": [], "precipitation_sum": []}}) == []
