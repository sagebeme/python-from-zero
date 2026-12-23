"""Check a file of amounts, one on each line, and add them up."""

import argparse
import sys


def main():
    """Check the file named on the command line, and return the exit code.

    Prints "Total: KES 1,700", or only 1700 with --quiet. A line that isn't a whole number above 0 is left out, and
    "Line 3: five hundred" goes to sys.stderr. Returns 0 if every line was good, and 1 if not, or if there's no file.
    """
    # `file` is needed. `--quiet` is a switch: action="store_true" makes it True when it's there.


if __name__ == "__main__":
    sys.exit(main())
