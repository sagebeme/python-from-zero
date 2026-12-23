# A generator gives everything only once. A list can be read as often as you like.
from collections.abc import Iterator


def payments() -> Iterator[int]:
    """Yield December's payments."""
    yield 500
    yield 500
    yield 100


december = list(payments())
print(f"Total: {sum(december)}")
print(f"Payments: {len(december)}")
