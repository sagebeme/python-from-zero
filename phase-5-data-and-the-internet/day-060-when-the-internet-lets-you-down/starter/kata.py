from collections.abc import Mapping


def retry_after(headers: Mapping[str, str], usual: float, longest: float = 60) -> float:
    """Return how many seconds to wait: what the header Retry-After says, but never more than `longest`.

    When the header is missing, negative or not a whole number, return `usual`.
    """
