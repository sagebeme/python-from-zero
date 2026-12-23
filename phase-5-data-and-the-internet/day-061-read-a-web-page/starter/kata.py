from urllib.parse import urldefrag, urljoin, urlsplit

from bs4 import BeautifulSoup


def links(html: str, page: str) -> list[str]:
    """Return the full addresses of the links on a page, each one once, in order, and only those on the same site.

    `page` is the page's own address. A part after # is left out.
    """
