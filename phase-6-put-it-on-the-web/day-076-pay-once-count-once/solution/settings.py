"""Every setting of the website, read in this one place."""

from collections.abc import Mapping
from dataclasses import dataclass, field


class SettingsError(Exception):
    """Something in the settings is missing or wrong. The message says what, and never shows a secret."""


@dataclass(frozen=True)
class Settings:
    """What the app needs to know before it can start."""

    callback_secret: str = field(repr=False)
    mpesa_url: str = "http://127.0.0.1:8001"
    our_url: str = "http://127.0.0.1:8000"


def read_settings(env: Mapping[str, str]) -> Settings:
    """Make the Settings from environment variables.

    UMOJA_CALLBACK_SECRET   needed, 32 letters or more: the last piece of the address M-Pesa answers to
    UMOJA_MPESA_URL         where M-Pesa is. Without it: the pretend one on this computer
    UMOJA_OUR_URL           where M-Pesa can reach us. Without it: this computer
    """
    secret = env.get("UMOJA_CALLBACK_SECRET", "")
    if len(secret) < 32:
        raise SettingsError("UMOJA_CALLBACK_SECRET is missing or too short: 32 letters or more.")
    return Settings(
        callback_secret=secret,
        mpesa_url=env.get("UMOJA_MPESA_URL", Settings.mpesa_url),
        our_url=env.get("UMOJA_OUR_URL", Settings.our_url),
    )
