"""End-to-end analysis pipeline."""

from __future__ import annotations

from dataclasses import dataclass

import pandas as pd

from matrix_ai.documents import Document, validate_documents
from matrix_ai.llm import complete
from matrix_ai.parser import parse_matrix
from matrix_ai.prompts import build_user_prompt


@dataclass(frozen=True)
class AnalysisResult:
    query: str
    documents: list[Document]
    matrix: pd.DataFrame
    raw_model_output: str


def run_analysis(query: str, documents: list[Document]) -> AnalysisResult:
    cleaned = validate_documents(documents)
    prompt = build_user_prompt(query, cleaned)
    raw_output = complete(prompt)
    matrix = parse_matrix(raw_output)
    return AnalysisResult(
        query=query.strip(),
        documents=cleaned,
        matrix=matrix,
        raw_model_output=raw_output,
    )
