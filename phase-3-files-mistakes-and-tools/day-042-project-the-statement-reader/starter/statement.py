"""Turn a file of M-Pesa messages into a report."""

import argparse
import sys

from reader import read_messages
from report import summary, write_payments, write_rejected


def main():
    """Read the file named on the command line, write both files, and print the summary.

    Options: --csv (payments.csv if it's left out) and --rejected (rejected.txt).
    Returns the exit code: 0, or 1 if the file isn't there. Then a message goes to sys.stderr, and nothing is written.
    """


if __name__ == "__main__":
    sys.exit(main())
