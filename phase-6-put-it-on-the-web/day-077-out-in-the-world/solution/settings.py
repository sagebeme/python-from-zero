"""Every setting of the website, read in this one place."""

from collections.abc import Mapping
from dataclasses import dataclass


class SettingsError(Exception):
    """Something in the settings is missing or wrong. The message says what."""


@dataclass(frozen=True)
class Settings:
    """What this small app needs. `https` is True on the host, and False on your own laptop."""

    database: str = "umoja.db"
    https: bool = False


def read_settings(env: Mapping[str, str]) -> Settings:
    """Make the Settings from UMOJA_DATABASE and UMOJA_HTTPS ("yes" or "no")."""
    https = env.get("UMOJA_HTTPS", "no")
    if https not in ("yes", "no"):
        raise SettingsError("UMOJA_HTTPS must be yes or no.")
    return Settings(database=env.get("UMOJA_DATABASE", "umoja.db"), https=https == "yes")
