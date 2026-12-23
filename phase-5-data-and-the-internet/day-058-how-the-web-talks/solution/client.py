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
    parts = urlsplit(url)
    return {
        "scheme": parts.scheme,
        "host": parts.hostname,
        "port": parts.port or (443 if parts.scheme == "https" else 80),
        "path": parts.path or "/",
        "query": {name: values[-1] for name, values in parse_qs(parts.query).items()},
    }


def explain(status: int) -> str:
    """Return what a status code means: "fine", "look elsewhere", "our mistake", "the server's mistake" or "unknown"."""
    meanings = {2: "fine", 3: "look elsewhere", 4: "our mistake", 5: "the server's mistake"}
    return meanings.get(status // 100, "unknown")


def get(url: str) -> tuple[int, str, str]:
    """Send a GET request and return (status, content type, text), also when the status is 400 or more.

    Raises urllib.error.URLError when no server answers.
    """
    try:
        response = urllib.request.urlopen(url, timeout=10)
    except urllib.error.HTTPError as error:
        response = error
    with response:
        return response.status, response.headers["Content-Type"], response.read().decode("utf-8")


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
