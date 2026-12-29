"""Prompt construction for matrix generation."""

from __future__ import annotations

from matrix_ai.config import CSV_MARKER, DEFAULT_COLUMNS
from matrix_ai.documents import Document

SYSTEM_PROMPT = """You are Matrix AI, a document comparison engine.
Return only a CSV table wrapped in --- markers.
Do not add commentary before or after the markers.
Each cell should be short, factual, and grounded in the supplied documents.
If a document does not mention a field, write "Not stated".
"""


def build_user_prompt(
    query: str,
    documents: list[Document],
    column_count: int = DEFAULT_COLUMNS,
) -> str:
    cleaned_query = query.strip()
    if not cleaned_query:
        raise ValueError("Query cannot be empty.")

    parts = [
        "Build a comparison matrix for the documents below.",
        f"User request: {cleaned_query}",
        f"Use exactly {column_count} columns.",
        "The first column must be Item.",
        "The last column must be What is missing?",
        "The middle columns must be the most useful comparison fields for the request.",
        "Each row is one document. The Item cell is the document or company name.",
        "Keep cells concise. Do not mix unrelated facts in one column.",
        f"Wrap the CSV with {CSV_MARKER} on its own line before and after the table.",
        "",
        "Documents:",
    ]
    for document in documents:
        parts.append(f"File name: {document.name}")
        parts.append("File content:")
        parts.append(document.text)
        parts.append("")
    return "\n".join(parts).strip() + "\n"
