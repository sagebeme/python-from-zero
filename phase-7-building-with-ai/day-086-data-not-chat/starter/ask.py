"""The connection from Day 81. Nothing to change here."""

import os

from openai import OpenAI


def connect() -> tuple[OpenAI, str]:
    """Return a client for the AI service in the settings, and the name of the model to use."""
    client = OpenAI(base_url=os.environ["AI_BASE_URL"], api_key=os.environ["AI_API_KEY"])
    return client, os.environ["AI_MODEL"]
