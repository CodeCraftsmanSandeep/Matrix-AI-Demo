"""Runtime settings for Matrix AI."""

from __future__ import annotations

import os

APP_NAME = "Matrix AI"
APP_TAGLINE = "Compare documents as a structured matrix, not a chat transcript."
MAX_FILES = 5
MIN_FILES = 1
MAX_FILE_BYTES = 200_000
DEFAULT_COLUMNS = 5
MODEL_NAME = "meta-llama/llama-4-scout-17b-16e-instruct"
TEMPERATURE = 0.2
MAX_COMPLETION_TOKENS = 2048
CSV_MARKER = "---"


def groq_api_key() -> str | None:
    """Return the Groq API key from the environment, if present."""
    key = os.getenv("GROQ_API_KEY", "").strip()
    return key or None
