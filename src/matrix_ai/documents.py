"""Load and validate uploaded or local text documents."""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

from matrix_ai.config import MAX_FILE_BYTES, MAX_FILES, MIN_FILES


class DocumentError(ValueError):
    """Raised when uploaded documents cannot be analyzed."""


@dataclass(frozen=True)
class Document:
    name: str
    text: str

    @property
    def char_count(self) -> int:
        return len(self.text)

    @property
    def word_count(self) -> int:
        return len(self.text.split())


def decode_bytes(payload: bytes, name: str) -> str:
    try:
        return payload.decode("utf-8")
    except UnicodeDecodeError as exc:
        raise DocumentError(f"{name} is not valid UTF-8 text.") from exc


def validate_documents(documents: list[Document]) -> list[Document]:
    if len(documents) < MIN_FILES:
        raise DocumentError("Upload at least one text file.")
    if len(documents) > MAX_FILES:
        raise DocumentError(f"Upload at most {MAX_FILES} text files.")

    cleaned: list[Document] = []
    seen: set[str] = set()
    for document in documents:
        name = document.name.strip() or "untitled.txt"
        text = document.text.strip()
        if not text:
            raise DocumentError(f"{name} is empty.")
        if document.char_count > MAX_FILE_BYTES:
            raise DocumentError(
                f"{name} is larger than {MAX_FILE_BYTES:,} characters."
            )
        key = name.lower()
        if key in seen:
            raise DocumentError(f"Duplicate file name: {name}")
        seen.add(key)
        cleaned.append(Document(name=name, text=text))
    return cleaned


def load_text_file(path: Path) -> Document:
    if path.suffix.lower() != ".txt":
        raise DocumentError(f"{path.name} is not a .txt file.")
    payload = path.read_bytes()
    return Document(name=path.name, text=decode_bytes(payload, path.name))


def load_directory(directory: Path) -> list[Document]:
    paths = sorted(directory.glob("*.txt"))
    documents = [load_text_file(path) for path in paths]
    return validate_documents(documents)
