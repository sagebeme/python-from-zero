"""Tell a member what they owe in fines."""

import argparse
import sys

MEMBERS = ["Halima", "Kevin", "Njeri", "Musa"]


def fine(late, absent):
    """Return the fine in shillings: 50 for each time late, 100 for each time absent."""
    return late * 50 + absent * 100


def main():
    """Read the command line, print the fine, and return the exit code: 0 if all went well, 1 if there's no such member.

    A number below 0 is a wrong command: parser.error() explains it and ends the program with 2.
    """
    parser = argparse.ArgumentParser(description="Tell a member what they owe in fines.")
    parser.add_argument("name", help="the member's first name")
    parser.add_argument("--late", type=int, default=0, help="how many times late")
    parser.add_argument("--absent", type=int, default=0, help="how many times absent")
    args = parser.parse_args()
    if args.late < 0 or args.absent < 0:
        parser.error("--late and --absent can't be below 0")
    if args.name not in MEMBERS:
        print(f"There's no member called {args.name}", file=sys.stderr)
        return 1
    print(f"{args.name} owes KES {fine(args.late, args.absent):,}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
