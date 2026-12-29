"""Extract and parse the CSV matrix returned by the model."""

from __future__ import annotations

import io
import re

import pandas as pd

from matrix_ai.config import CSV_MARKER


class MatrixParseError(ValueError):
    """Raised when the model output cannot be turned into a table."""


MARKER_PATTERN = re.compile(
    rf"{re.escape(CSV_MARKER)}\s*(.*?)\s*{re.escape(CSV_MARKER)}",
    re.DOTALL,
)


def extract_csv_block(model_output: str) -> str:
    match = MARKER_PATTERN.search(model_output)
    if not match:
        raise MatrixParseError("No CSV data found between --- markers.")
    csv_text = match.group(1).strip()
    if not csv_text:
        raise MatrixParseError("The CSV block between --- markers is empty.")
    return csv_text


def parse_matrix(model_output: str) -> pd.DataFrame:
    csv_text = extract_csv_block(model_output)
    try:
        frame = pd.read_csv(io.StringIO(csv_text))
    except Exception as exc:  # pandas raises ParserError and others
        raise MatrixParseError(f"Failed to parse CSV from the model: {exc}") from exc
    if frame.empty:
        raise MatrixParseError("The parsed matrix has no rows.")
    frame.columns = [str(column).strip() for column in frame.columns]
    return frame
