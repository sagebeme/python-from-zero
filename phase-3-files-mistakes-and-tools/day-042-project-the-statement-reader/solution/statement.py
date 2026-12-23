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
    parser = argparse.ArgumentParser(description="Turn a file of M-Pesa messages into a report.")
    parser.add_argument("messages", help="a text file with one message on each line")
    parser.add_argument("--csv", default="payments.csv", help="where the payments go")
    parser.add_argument("--rejected", default="rejected.txt", help="where the lines go that can't be used")
    args = parser.parse_args()
    try:
        with open(args.messages, encoding="utf-8") as file:
            payments, rejected, repeats = read_messages(file)
    except FileNotFoundError:
        print(f"There's no file called {args.messages}", file=sys.stderr)
        return 1
    write_payments(args.csv, payments)
    write_rejected(args.rejected, rejected)
    for line in summary(payments, rejected, repeats):
        print(line)
    return 0


if __name__ == "__main__":
    sys.exit(main())
