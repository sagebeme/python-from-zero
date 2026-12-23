from bs4 import BeautifulSoup
from fastapi.testclient import TestClient


def broken_links(client: TestClient, start: str = "/") -> list[str]:
    """Visit `start` and every page of this website you can reach from it by links, each page once.

    Return the addresses that didn't answer 200, sorted. Links that don't start with "/" lead elsewhere: skip them.
    """
    to_visit, seen, broken = [start], {start}, []
    while to_visit:
        address = to_visit.pop()
        page = client.get(address)
        if page.status_code != 200:
            broken.append(address)
            continue
        for link in BeautifulSoup(page.text, "html.parser").find_all("a", href=True):
            href = str(link["href"])
            if href.startswith("/") and href not in seen:
                seen.add(href)
                to_visit.append(href)
    return sorted(broken)
