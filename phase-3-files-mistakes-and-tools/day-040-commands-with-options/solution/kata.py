"""Greet a member in Swahili or English."""

import argparse

GREETINGS = {"sw": "Karibu", "en": "Welcome"}


def main():
    """Print a greeting for the name on the command line. --language is "sw" (the default) or "en", nothing else."""
    parser = argparse.ArgumentParser(description="Greet a member.")
    parser.add_argument("name")
    parser.add_argument("--language", choices=["sw", "en"], default="sw")
    args = parser.parse_args()
    print(f"{GREETINGS[args.language]}, {args.name}!")


if __name__ == "__main__":
    main()
