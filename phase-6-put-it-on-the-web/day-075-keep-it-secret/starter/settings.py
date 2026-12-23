"""Every setting of the website, read in this one place."""

from collections.abc import Mapping
from dataclasses import dataclass, field


class SettingsError(Exception):
    """Something in the settings is missing or wrong. The message says what, and never shows a secret."""


@dataclass(frozen=True)
class Settings:
    """What the app needs to know before it can start."""

    # Careful: printing a Settings must not show the key. field(repr=False) leaves a field out (Day 48).
    secret_key: str
    database: str = "umoja.db"
    https: bool = False


def read_settings(env: Mapping[str, str]) -> Settings:
    """Make the Settings from environment variables. `env` is os.environ, or a dictionary in a test.

    UMOJA_SECRET_KEY   needed, 32 letters or more
    UMOJA_DATABASE     where the database is. Without it: umoja.db
    UMOJA_HTTPS        "yes" or "no". Without it: no

    Raises SettingsError with every problem in one message, so that nobody has to start the app three times.
    """
