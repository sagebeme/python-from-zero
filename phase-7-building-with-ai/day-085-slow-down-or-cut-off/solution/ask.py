"""The connection from Day 81, with two settings changed for this lesson. Nothing to change here."""

import os

from openai import OpenAI


def connect(timeout: float = 60) -> tuple[OpenAI, str]:
    """Return a client for the AI service in the settings, and the name of the model to use.

    The client gives up after `timeout` seconds of silence, and doesn't try again by itself: that's your job today.
    """
    client = OpenAI(
        base_url=os.environ["AI_BASE_URL"], api_key=os.environ["AI_API_KEY"], timeout=timeout, max_retries=0
    )
    return client, os.environ["AI_MODEL"]
