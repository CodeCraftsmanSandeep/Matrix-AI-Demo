"""Groq client wrapper."""

from __future__ import annotations

from groq import Groq

from matrix_ai.config import (
    MAX_COMPLETION_TOKENS,
    MODEL_NAME,
    TEMPERATURE,
    groq_api_key,
)
from matrix_ai.prompts import SYSTEM_PROMPT


class LLMError(RuntimeError):
    """Raised when the Groq request cannot be completed."""


def complete(user_prompt: str) -> str:
    api_key = groq_api_key()
    if not api_key:
        raise LLMError(
            "GROQ_API_KEY is not set. Copy .env.example to .env and add your key."
        )

    client = Groq(api_key=api_key)
    try:
        completion = client.chat.completions.create(
            model=MODEL_NAME,
            messages=[
                {"role": "system", "content": SYSTEM_PROMPT},
                {"role": "user", "content": user_prompt},
            ],
            temperature=TEMPERATURE,
            max_completion_tokens=MAX_COMPLETION_TOKENS,
            top_p=1,
            stream=True,
        )
    except Exception as exc:
        raise LLMError(f"Groq request failed: {exc}") from exc

    chunks: list[str] = []
    for chunk in completion:
        content = chunk.choices[0].delta.content
        if content:
            chunks.append(content)
    output = "".join(chunks).strip()
    if not output:
        raise LLMError("The model returned an empty response.")
    return output
