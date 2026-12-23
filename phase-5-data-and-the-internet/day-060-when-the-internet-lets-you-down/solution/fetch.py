"""Ask a server that has bad days: wait a little, try again, and know when to stop."""

import json
import sys
import time
from collections.abc import Callable
from pathlib import Path
from typing import Any

import requests


def worth_retrying(status: int, method: str = "GET") -> bool:
    """Return True when the same request may work a moment later, and repeating it does no harm.

    That's status 429 and everything from 500 to 599, and only for GET.
    """
    return method == "GET" and (status == 429 or 500 <= status <= 599)


def waits(tries: int, first: float = 1) -> list[float]:
    """Return the seconds to wait between `tries` tries. Each wait is twice the one before: waits(4) is [1, 2, 4]."""
    return [first * 2**n for n in range(tries - 1)]


def fetch(
    url: str, tries: int = 4, timeout: float = 5, sleep: Callable[[float], object] = time.sleep
) -> requests.Response:
    """GET `url` and return the good answer, trying up to `tries` times.

    It tries again after a timeout, a failed connection, or a status that's worth_retrying. Before each new try it
    calls `sleep` with the next number from waits(tries). Any other bad status raises requests.HTTPError at once.
    When the last try fails too, its error is raised.
    """
    for wait in [*waits(tries), None]:  # None: this is the last try
        try:
            response = requests.get(url, timeout=timeout)
        except (requests.Timeout, requests.ConnectionError):
            if wait is None:
                raise
        else:
            if wait is None or not worth_retrying(response.status_code):
                response.raise_for_status()
                return response
        sleep(wait)
    raise AssertionError("the last try always returns or raises")


def fetch_or_saved(url: str, path: Path, sleep: Callable[[float], object] = time.sleep) -> tuple[Any, bool]:
    """Return (data, True) with fresh JSON data from `url`, and save it in the file `path` for a bad day.

    When fetching fails, return (data, False) with the data saved last time. If there's none, the error goes on.
    """
    try:
        data = fetch(url, sleep=sleep).json()
    except requests.RequestException:
        if not path.exists():
            raise
        return json.loads(path.read_text(encoding="utf-8")), False
    path.write_text(json.dumps(data), encoding="utf-8")
    return data, True


def main() -> None:
    server = sys.argv[1] if len(sys.argv) > 1 else "http://127.0.0.1:8060"

    def wait_aloud(seconds: float) -> None:
        print(f"  no luck, waiting {seconds} s")
        time.sleep(seconds)

    for address in ["/steady", "/flaky", "/down"]:
        print(address)
        try:
            print(f"  {fetch(server + address, tries=3, sleep=wait_aloud).json()}")
        except requests.RequestException as error:
            print(f"  gave up: {type(error).__name__}")


if __name__ == "__main__":
    main()
