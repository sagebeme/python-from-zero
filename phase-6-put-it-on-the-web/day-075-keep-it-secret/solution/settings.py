"""Every setting of the website, read in this one place."""

from collections.abc import Mapping
from dataclasses import dataclass, field


class SettingsError(Exception):
    """Something in the settings is missing or wrong. The message says what, and never shows a secret."""


@dataclass(frozen=True)
class Settings:
    """What the app needs to know before it can start."""

    secret_key: str = field(repr=False)
    database: str = "umoja.db"
    https: bool = False


def read_settings(env: Mapping[str, str]) -> Settings:
    """Make the Settings from environment variables. `env` is os.environ, or a dictionary in a test.

    UMOJA_SECRET_KEY   needed, 32 letters or more
    UMOJA_DATABASE     where the database is. Without it: umoja.db
    UMOJA_HTTPS        "yes" or "no". Without it: no

    Raises SettingsError with every problem in one message, so that nobody has to start the app three times.
    """
    problems = []
    secret_key = env.get("UMOJA_SECRET_KEY", "")
    if not secret_key:
        problems.append("UMOJA_SECRET_KEY is missing.")
    elif len(secret_key) < 32:
        problems.append("UMOJA_SECRET_KEY is too short: 32 letters or more.")
    https = env.get("UMOJA_HTTPS", "no")
    if https not in ("yes", "no"):
        problems.append("UMOJA_HTTPS must be yes or no.")
    if problems:
        raise SettingsError(" ".join(problems))
    return Settings(secret_key=secret_key, database=env.get("UMOJA_DATABASE", "umoja.db"), https=https == "yes")
