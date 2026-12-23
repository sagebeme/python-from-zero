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
    soup = BeautifulSoup(html, "html.parser")
    items = []
    for row in soup.select("#prices tr"):
        cells = [cell.get_text(strip=True) for cell in row.select("td")]
        if cells:
            name, pack, price = cells
            digits = price.removeprefix("KES").replace(",", "").strip()
            items.append(Item(name, pack, int(digits) if digits.isdigit() else None))
    return items


def allowed(robots: str, url: str) -> bool:
    """Return True when the text of a robots.txt lets our program (AGENT) read `url`."""
    rules = RobotFileParser()
    rules.parse(robots.splitlines())
    return rules.can_fetch(AGENT, url)


def get_page(site: str, path: str) -> str:
    """Return the HTML of the page `path` at `site`, after asking the site's robots.txt.

    No robots.txt (a 404) means there are no rules. Raises PermissionError, without asking for the page, when the rules
    say no, and requests.HTTPError for a bad status. Every request carries our name in the header User-Agent.
    """
    headers = {"User-Agent": AGENT}
    answer = requests.get(f"{site}/robots.txt", headers=headers, timeout=10)
    if answer.status_code != 404:
        answer.raise_for_status()
        if not allowed(answer.text, site + path):
            raise PermissionError(f"robots.txt asks programs to stay away from {path}")
    page = requests.get(site + path, headers=headers, timeout=10)
    page.raise_for_status()
    return page.text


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
