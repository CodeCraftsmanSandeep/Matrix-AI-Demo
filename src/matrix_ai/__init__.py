"""Matrix AI: multi-document comparison matrices from uploaded text files."""

from matrix_ai.config import APP_NAME, MAX_FILES, MODEL_NAME
from matrix_ai.pipeline import AnalysisResult, run_analysis

__all__ = [
    "APP_NAME",
    "MAX_FILES",
    "MODEL_NAME",
    "AnalysisResult",
    "run_analysis",
]

__version__ = "1.0.0"
