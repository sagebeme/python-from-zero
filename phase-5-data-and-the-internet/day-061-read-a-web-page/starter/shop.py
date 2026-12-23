"""Read a shop's prices from its web page, and only if the shop allows it.

Start server.py in a second terminal first.
"""

import sys
from dataclasses import dataclass
from urllib.robotparser import RobotFileParser

import requests
from bs4 import BeautifulSoup

AGENT = "UmojaPriceReader/1.0"  # the name our program gives itself, so the shop knows who's visiting


@dataclass(frozen=True)
class Item:
    """One thing the shop sells. The price is in whole shillings, or None when it's sold out."""

    name: str
    pack: str
    price: int | None


def read_prices(html: str) -> list[Item]:
    """Return the items in the table with the id "prices", in the page's order."""


def allowed(robots: str, url: str) -> bool:
    """Return True when the text of a robots.txt lets our program (AGENT) read `url`."""


def get_page(site: str, path: str) -> str:
    """Return the HTML of the page `path` at `site`, after asking the site's robots.txt.

    No robots.txt (a 404) means there are no rules. Raises PermissionError, without asking for the page, when the rules
    say no, and requests.HTTPError for a bad status. Every request carries our name in the header User-Agent.
    """


def main() -> None:
    site = sys.argv[1] if len(sys.argv) > 1 else "http://127.0.0.1:8061"
    try:
        for item in read_prices(get_page(site, "/prices.html")):
            price = "sold out" if item.price is None else f"KES {item.price:,}"
            print(f"{item.name:<20} {item.pack:<12} {price:>9}")
        get_page(site, "/customers")
    except requests.ConnectionError:
        sys.exit(f"Nobody answers at {site}. Is server.py running in another terminal?")
    except PermissionError as error:
        print(f"Left alone: {error}")


if __name__ == "__main__":
    main()
