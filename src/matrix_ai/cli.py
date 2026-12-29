"""Command-line interface for Matrix AI."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

from dotenv import load_dotenv

from matrix_ai import __version__
from matrix_ai.documents import DocumentError, load_directory
from matrix_ai.llm import LLMError
from matrix_ai.parser import MatrixParseError
from matrix_ai.pipeline import run_analysis


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="matrix-ai",
        description="Compare text documents and print a Matrix AI table.",
    )
    parser.add_argument(
        "query",
        help="Question or comparison request for the uploaded documents.",
    )
    parser.add_argument(
        "--docs",
        type=Path,
        default=Path("Sample-data/Example1"),
        help="Directory of .txt files to compare.",
    )
    parser.add_argument(
        "--csv",
        type=Path,
        help="Optional path to write the matrix as CSV.",
    )
    parser.add_argument(
        "--version",
        action="version",
        version=f"matrix-ai {__version__}",
    )
    return parser


def main(argv: list[str] | None = None) -> int:
    load_dotenv()
    args = build_parser().parse_args(argv)
    try:
        documents = load_directory(args.docs)
        result = run_analysis(args.query, documents)
    except (DocumentError, LLMError, MatrixParseError, ValueError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1

    print(result.matrix.to_string(index=False))
    if args.csv:
        result.matrix.to_csv(args.csv, index=False)
        print(f"\nWrote {args.csv}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
