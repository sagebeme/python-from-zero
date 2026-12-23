"""Every setting of the website, read in this one place."""

from collections.abc import Mapping
from dataclasses import dataclass, field


class SettingsError(Exception):
    """Something in the settings is missing or wrong. The message says what, and never shows a secret."""


@dataclass(frozen=True)
class Settings:
    """What the app needs to know before it can start."""

    secret_key: str = field(repr=False)
    callback_secret: str = field(repr=False)
    database: str = "umoja.db"
    https: bool = False
    mpesa_url: str = "http://127.0.0.1:8001"
    our_url: str = "http://127.0.0.1:8000"


def read_settings(env: Mapping[str, str]) -> Settings:
    """Make the Settings from environment variables. .env.example explains each of them.

    Raises SettingsError with every problem in one message.
    """
    problems = [
        f"{name} is missing or too short: 32 letters or more."
        for name in ("UMOJA_SECRET_KEY", "UMOJA_CALLBACK_SECRET")
        if len(env.get(name, "")) < 32
    ]
    https = env.get("UMOJA_HTTPS", "no")
    if https not in ("yes", "no"):
        problems.append("UMOJA_HTTPS must be yes or no.")
    if problems:
        raise SettingsError(" ".join(problems))
    return Settings(
        secret_key=env["UMOJA_SECRET_KEY"],
        callback_secret=env["UMOJA_CALLBACK_SECRET"],
        database=env.get("UMOJA_DATABASE", Settings.database),
        https=https == "yes",
        mpesa_url=env.get("UMOJA_MPESA_URL", Settings.mpesa_url),
        our_url=env.get("UMOJA_OUR_URL", Settings.our_url),
    )
