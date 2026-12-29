import pytest

from matrix_ai.documents import Document
from matrix_ai.prompts import SYSTEM_PROMPT, build_user_prompt


def test_prompt_includes_query_and_files() -> None:
    documents = [
        Document(name="Deltacore.txt", text="Revenue grew 40%."),
        Document(name="Kronex.txt", text="Order book is $1.19 billion."),
    ]
    prompt = build_user_prompt("Compare growth and backlog.", documents)
    assert "Compare growth and backlog." in prompt
    assert "Deltacore.txt" in prompt
    assert "Kronex.txt" in prompt
    assert "Item" in prompt
    assert "What is missing?" in prompt
    assert "---" in prompt


def test_empty_query_is_rejected() -> None:
    documents = [Document(name="a.txt", text="hello")]
    with pytest.raises(ValueError, match="empty"):
        build_user_prompt("   ", documents)


def test_system_prompt_requires_csv_markers() -> None:
    assert "CSV" in SYSTEM_PROMPT
    assert "---" in SYSTEM_PROMPT
