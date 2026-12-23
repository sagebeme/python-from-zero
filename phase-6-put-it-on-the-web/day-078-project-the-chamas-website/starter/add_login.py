"""Give a member a password.

python course.py run 78 add_login.py 0700000105
python course.py run 78 add_login.py 0700000101 --treasurer
"""

import argparse
import os
import sys
from contextlib import closing
from getpass import getpass  # like input(), but what you type doesn't show on the screen

import database
from passwords import hash_password
from settings import read_settings

SHORTEST = 15


def main() -> int:
    parser = argparse.ArgumentParser(description="Give a member a password for Umoja's website.")
    parser.add_argument("phone", help="the member's phone number, for example 0700000105")
    parser.add_argument("--treasurer", action="store_true", help="this member may see and record everything")
    args = parser.parse_args()
    password = getpass(f"New password for {args.phone} ({SHORTEST} letters or more, you won't see them): ")
    if len(password) < SHORTEST:
        print(f"Too short. Use {SHORTEST} letters or more: four or five words are easy to remember.", file=sys.stderr)
        return 1
    path = read_settings(os.environ).database
    database.create_if_missing(path)
    role = "treasurer" if args.treasurer else "member"
    with closing(database.connect(path)) as db:
        if not database.set_login(db, args.phone, hash_password(password), role):
            print("There is no member with that phone number.", file=sys.stderr)
            return 1
    print(f"Done. They can log in now, as {role}.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
