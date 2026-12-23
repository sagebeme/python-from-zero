"""Which Python is running this?"""

import sys


def describe(prefix, base_prefix):
    """Return "in a virtual environment: " and `prefix` if the two are different, or "the computer's own Python"."""
    if prefix != base_prefix:
        return f"in a virtual environment: {prefix}"
    return "the computer's own Python"


if __name__ == "__main__":
    print(describe(sys.prefix, sys.base_prefix))
