"""Ask a web server for something, the way a browser does. Start server.py in a second terminal first."""

import sys
import urllib.error
import urllib.request
from urllib.parse import parse_qs, urlsplit


def take_apart(url: str) -> dict[str, object]:
    """Return the parts of a URL in a dictionary with the keys scheme, host, port, path and query.

    query is a dictionary itself, with the last value for each name. Without a port in the URL, port is 443 for https
    and 80 for http. An empty path becomes "/".
    """


def explain(status: int) -> str:
    """Return what a status code means: "fine", "look elsewhere", "our mistake", "the server's mistake" or "unknown"."""


def get(url: str) -> tuple[int, str, str]:
    """Send a GET request and return (status, content type, text), also when the status is 400 or more.

    Raises urllib.error.URLError when no server answers.
    """


def main() -> None:
    server = sys.argv[1] if len(sys.argv) > 1 else "http://127.0.0.1:8058"
    for path in ["/", "/next-meeting", "/hello?name=Halima", "/hello", "/loans"]:
        try:
            status, content_type, text = get(server + path)
        except urllib.error.URLError:
            sys.exit(f"Nobody answers at {server}. Is server.py running in another terminal?")
        print(f"GET {path}")
        print(f"  {status} ({explain(status)}), {content_type}")
        print(f"  {text}")


if __name__ == "__main__":
    main()
