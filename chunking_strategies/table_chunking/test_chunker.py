"""Tests for table-specific chunking module."""

import pytest
from chunker import (
    detect_table_in_text,
    _format_table,
    _table_to_markdown,
    _table_to_csv,
    _table_to_dict
)


def test_table_to_markdown():
    """Test table to markdown conversion."""
    table = [
        ["Header1", "Header2", "Header3"],
        ["Value1", "Value2", "Value3"],
        ["Value4", "Value5", "Value6"]
    ]

    result = _table_to_markdown(table)

    assert "Header1" in result
    assert "|" in result
    assert "---" in result
    assert "Value1" in result


def test_table_to_csv():
    """Test table to CSV conversion."""
    table = [
        ["Name", "Age", "City"],
        ["Alice", "30", "NYC"],
        ["Bob", "25", "LA"]
    ]

    result = _table_to_csv(table)

    assert "Name,Age,City" in result
    assert "Alice,30,NYC" in result


def test_table_to_dict():
    """Test table to dictionary conversion."""
    table = [
        ["Name", "Age", "City"],
        ["Alice", "30", "NYC"],
        ["Bob", "25", "LA"]
    ]

    result = _table_to_dict(table)

    assert len(result) == 2
    assert result[0]["Name"] == "Alice"
    assert result[0]["Age"] == "30"
    assert result[1]["Name"] == "Bob"


def test_format_table():
    """Test generic table formatting."""
    table = [["A", "B"], ["1", "2"]]

    markdown = _format_table(table, "markdown")
    assert "|" in markdown

    csv = _format_table(table, "csv")
    assert "A,B" in csv

    dict_result = _format_table(table, "dict")
    assert isinstance(dict_result, list)


def test_detect_table_in_text_markdown():
    """Test detection of markdown tables in text."""
    text = """
Some text before the table.

| Column1 | Column2 | Column3 |
|---------|---------|---------|
| Value1  | Value2  | Value3  |
| Value4  | Value5  | Value6  |

Some text after the table.
"""

    tables = detect_table_in_text(text)

    assert len(tables) > 0
    assert tables[0]["type"] == "markdown_table"
    assert "|" in tables[0]["text"]


def test_detect_table_in_text_whitespace():
    """Test detection of whitespace-separated tables."""
    text = """
Text before.

Column1    Column2    Column3
Value1     Value2     Value3
Value4     Value5     Value6
Value7     Value8     Value9

Text after.
"""

    tables = detect_table_in_text(text)

    # Should detect at least one table
    assert len(tables) > 0


def test_detect_table_empty():
    """Test table detection with no tables."""
    text = "This is just regular text with no tables."

    tables = detect_table_in_text(text)

    assert len(tables) == 0


def test_table_to_dict_empty():
    """Test dict conversion with empty table."""
    result = _table_to_dict([])
    assert result == []


def test_table_to_dict_single_row():
    """Test dict conversion with only header."""
    table = [["Header1", "Header2"]]
    result = _table_to_dict(table)
    assert result == []


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
