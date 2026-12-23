"""Give a member a password: python course.py run 73 add_login.py 0700000105"""

import argparse
import sys
from contextlib import closing
from getpass import getpass  # like input(), but what you type doesn't show on the screen

import database
from passwords import hash_password

SHORTEST = 15


def main() -> int:
    parser = argparse.ArgumentParser(description="Give a member a password for Umoja's website.")
    parser.add_argument("phone", help="the member's phone number, for example 0700000105")
    phone = parser.parse_args().phone
    password = getpass(f"New password for {phone} ({SHORTEST} letters or more, you won't see them): ")
    if len(password) < SHORTEST:
        print(f"Too short. Use {SHORTEST} letters or more: four or five words are easy to remember.", file=sys.stderr)
        return 1
    database.create_if_missing(database.DATABASE)
    with closing(database.connect(database.DATABASE)) as db:
        if not database.set_password_hash(db, phone, hash_password(password)):
            print("There is no member with that phone number.", file=sys.stderr)
            return 1
    print("Done. They can log in now.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
