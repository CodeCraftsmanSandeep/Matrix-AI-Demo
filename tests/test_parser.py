import pytest

from matrix_ai.parser import MatrixParseError, extract_csv_block, parse_matrix

SAMPLE_OUTPUT = """
Here is the table.
---
Item,Revenue,What is missing?
Deltacore,$104 million,Plant load factor
Kronex,Not stated,SaaS retention
---
Thanks.
"""


def test_extract_csv_block() -> None:
    csv_text = extract_csv_block(SAMPLE_OUTPUT)
    assert csv_text.startswith("Item,Revenue")
    assert "Deltacore" in csv_text


def test_parse_matrix_returns_rows() -> None:
    frame = parse_matrix(SAMPLE_OUTPUT)
    assert list(frame.columns) == ["Item", "Revenue", "What is missing?"]
    assert frame.iloc[0]["Item"] == "Deltacore"
    assert len(frame) == 2


def test_missing_markers_raise() -> None:
    with pytest.raises(MatrixParseError, match="markers"):
        parse_matrix("Item,Revenue\nA,1")


def test_empty_csv_block_raises() -> None:
    with pytest.raises(MatrixParseError, match="empty"):
        parse_matrix("---\n\n---")
