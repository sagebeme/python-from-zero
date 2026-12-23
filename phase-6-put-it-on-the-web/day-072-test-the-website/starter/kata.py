from bs4 import BeautifulSoup
from fastapi.testclient import TestClient


def broken_links(client: TestClient, start: str = "/") -> list[str]:
    """Visit `start` and every page of this website you can reach from it by links, each page once.

    Return the addresses that didn't answer 200, sorted. Links that don't start with "/" lead elsewhere: skip them.
    """
