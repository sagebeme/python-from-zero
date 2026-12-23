"""Tell a member what they owe in fines."""

import argparse
import sys

MEMBERS = ["Halima", "Kevin", "Njeri", "Musa"]


def fine(late, absent):
    """Return the fine in shillings: 50 for each time late, 100 for each time absent."""


def main():
    """Read the command line, print the fine, and return the exit code: 0 if all went well, 1 if there's no such member.

    A number below 0 is a wrong command: parser.error() explains it and ends the program with 2.
    """
    # 1. Make the parser: `name`, `--late` and `--absent` (whole numbers, 0 if they're left out).
    # 2. A name that isn't in MEMBERS: a message to sys.stderr, and return 1.
    # 3. Otherwise print, for example: Kevin owes KES 200


if __name__ == "__main__":
    sys.exit(main())
