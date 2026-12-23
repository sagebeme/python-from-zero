"""Check a file of amounts, one on each line, and add them up."""

import argparse
import sys


def main():
    """Check the file named on the command line, and return the exit code.

    Prints "Total: KES 1,700", or only 1700 with --quiet. A line that isn't a whole number above 0 is left out, and
    "Line 3: five hundred" goes to sys.stderr. Returns 0 if every line was good, and 1 if not, or if there's no file.
    """
    parser = argparse.ArgumentParser(description="Check a file of amounts and add them up.")
    parser.add_argument("file", help="a text file with one amount on each line")
    parser.add_argument("--quiet", action="store_true", help="print only the number")
    args = parser.parse_args()

    total = 0
    code = 0
    try:
        with open(args.file, encoding="utf-8") as file:
            for number, line in enumerate(file, start=1):
                text = line.strip()
                try:
                    amount = int(text)
                except ValueError:
                    amount = 0
                if amount < 1:
                    print(f"Line {number}: {text}", file=sys.stderr)
                    code = 1
                else:
                    total = total + amount
    except FileNotFoundError:
        print(f"There's no file called {args.file}", file=sys.stderr)
        return 1

    if args.quiet:
        print(total)
    else:
        print(f"Total: KES {total:,}")
    return code


if __name__ == "__main__":
    sys.exit(main())
