"""Passwords: we keep a hash, and never the password itself."""

import hashlib
import hmac
import secrets

# How much work one hash costs: one of the settings OWASP recommends for scrypt (read in December 2026).
N, R, P = 2**14, 8, 5


def hash_password(password: str) -> str:
    """Return what we store for a new password: "scrypt$16384$8$5$salt$hash", the last two in hex.

    The salt is new and random each time, so the same password never gives the same text twice.
    """
    salt = secrets.token_bytes(16)
    key = hashlib.scrypt(password.encode(), salt=salt, n=N, r=R, p=P)
    return f"scrypt${N}${R}${P}${salt.hex()}${key.hex()}"


def check_password(password: str, stored: str) -> bool:
    """Is this the password that `stored` was made from? The costs and the salt are read from `stored`."""
    _, n, r, p, salt, key = stored.split("$")
    again = hashlib.scrypt(password.encode(), salt=bytes.fromhex(salt), n=int(n), r=int(r), p=int(p))
    return hmac.compare_digest(again, bytes.fromhex(key))


# A hash that belongs to nobody. See login() in app.py.
NOBODY = hash_password(secrets.token_hex(16))
