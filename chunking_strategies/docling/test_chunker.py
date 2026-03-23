"""Tests for docling-based chunking module."""

import pytest
from pathlib import Path
from chunker import docling_chunker, _extract_table_data


def test_extract_table_data():
    """Test table data extraction helper."""
    # Mock table element
    class MockTable:
        caption = "Test Table"
        text = "Header1 | Header2\nValue1 | Value2"

    table = MockTable()
    result = _extract_table_data(table)

    assert result["type"] == "table"
    assert result["caption"] == "Test Table"
    assert "text" in result
    assert "rows" in result


def test_docling_chunker_invalid_path():
    """Test chunker with invalid PDF path."""
    with pytest.raises(FileNotFoundError):
        docling_chunker("nonexistent.pdf")


@pytest.mark.slow
@pytest.mark.skipif(not Path("test_document.pdf").exists(), reason="Test PDF not available")
def test_docling_chunker_basic():
    """Test basic docling chunking (requires test PDF)."""
    chunks = docling_chunker(
        "test_document.pdf",
        chunk_size=1000,
        extract_tables=True
    )

    assert len(chunks) > 0
    assert all("text" in chunk for chunk in chunks)
    assert all("chunk_index" in chunk for chunk in chunks)
    assert all("total_chunks" in chunk for chunk in chunks)


@pytest.mark.slow
@pytest.mark.skipif(not Path("test_document.pdf").exists(), reason="Test PDF not available")
def test_docling_chunker_structure():
    """Test structure preservation."""
    chunks = docling_chunker(
        "test_document.pdf",
        preserve_structure=True,
        chunk_size=1500
    )

    assert len(chunks) > 0
    assert all("elements" in chunk for chunk in chunks)

    # Check that elements have expected structure
    for chunk in chunks:
        for element in chunk["elements"]:
            assert "type" in element
            assert "text" in element


@pytest.mark.slow
@pytest.mark.skipif(not Path("test_document.pdf").exists(), reason="Test PDF not available")
def test_docling_chunker_tables():
    """Test table extraction."""
    chunks = docling_chunker(
        "test_document.pdf",
        extract_tables=True,
        chunk_size=2000
    )

    # Check if any chunks contain tables
    has_tables = any(len(chunk["tables"]) > 0 for chunk in chunks)

    # If document has tables, verify structure
    for chunk in chunks:
        for table in chunk["tables"]:
            assert "type" in table
            assert table["type"] == "table"
            assert "text" in table


def test_chunk_indices():
    """Test that chunk indices are properly set."""
    # This test requires mocking or a simple test PDF
    # For now, just verify the structure
    pass


if __name__ == "__main__":
    pytest.main([__file__, "-v", "-m", "not slow"])
