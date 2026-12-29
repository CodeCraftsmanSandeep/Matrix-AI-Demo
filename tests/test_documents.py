from pathlib import Path

import pytest

from matrix_ai.documents import (
    Document,
    DocumentError,
    load_directory,
    validate_documents,
)

SAMPLE_DIR = Path(__file__).resolve().parents[1] / "Sample-data" / "Example1"


def test_load_sample_directory() -> None:
    documents = load_directory(SAMPLE_DIR)
    names = [document.name for document in documents]
    assert names == ["Deltacore.txt", "Kronex.txt", "Noventa.txt", "Virexa.txt"]
    assert all(document.word_count > 20 for document in documents)


def test_rejects_empty_document() -> None:
    with pytest.raises(DocumentError, match="empty"):
        validate_documents([Document(name="blank.txt", text="   ")])


def test_rejects_too_many_files() -> None:
    documents = [Document(name=f"file{i}.txt", text=f"content {i}") for i in range(6)]
    with pytest.raises(DocumentError, match="at most 5"):
        validate_documents(documents)


def test_rejects_duplicate_names() -> None:
    documents = [
        Document(name="Notes.txt", text="alpha"),
        Document(name="notes.txt", text="beta"),
    ]
    with pytest.raises(DocumentError, match="Duplicate"):
        validate_documents(documents)
