# Three payments, but it says 0. Mend it, so that it prints: Total: 1100 and then Payments: 3
from collections.abc import Iterator


def payments() -> Iterator[int]:
    """Yield December's payments."""
    yield 500
    yield 500
    yield 100


december = payments()
print(f"Total: {sum(december)}")
print(f"Payments: {len(list(december))}")
