"""Tests for document-based chunking module."""

import pytest
from chunker import chunk_by_structure, _split_into_sentences


def test_chunk_by_structure_basic():
    """Test basic structure-based chunking."""
    text = """
# Introduction
This is the introduction section.

# Methods
This describes the methods used.

# Results
Here are the results.
"""

    chunks = chunk_by_structure(text, min_chunk_size=10, max_chunk_size=500)

    assert len(chunks) > 0
    assert all("text" in chunk for chunk in chunks)
    assert all("section" in chunk for chunk in chunks)


def test_chunk_by_structure_numbered_sections():
    """Test chunking with numbered sections."""
    text = """
1. Introduction
This is the first section.

2. Background
This is the second section.

3. Methodology
This is the third section.
"""

    chunks = chunk_by_structure(text, min_chunk_size=10)

    assert len(chunks) >= 2
    # At least one chunk should have a section header
    assert any(chunk["section"] for chunk in chunks)


def test_chunk_by_structure_empty():
    """Test structure chunking with empty input."""
    chunks = chunk_by_structure("", min_chunk_size=10)
    assert chunks == []


def test_chunk_by_structure_custom_patterns():
    """Test chunking with custom header patterns."""
    text = """
Article 1
First article content.

Article 2
Second article content.

Article 3
Third article content.
"""

    custom_patterns = [r'^Article\s+\d+']
    chunks = chunk_by_structure(
        text,
        header_patterns=custom_patterns,
        min_chunk_size=10
    )

    assert len(chunks) > 0
    # Check that Article headers are recognized
    sections = [chunk["section"] for chunk in chunks if chunk["section"]]
    assert any("Article" in s for s in sections if s)


def test_chunk_by_structure_max_size():
    """Test that chunks respect max size."""
    # Create a large text block
    text = "# Header\n" + "This is a sentence. " * 500

    chunks = chunk_by_structure(text, max_chunk_size=1000)

    # Most chunks should be within max size
    assert all(chunk["size"] <= 1200 for chunk in chunks)  # Small margin


def test_chunk_metadata():
    """Test that chunks contain expected metadata."""
    text = """
# Section 1
Content here.

# Section 2
More content.
"""

    chunks = chunk_by_structure(text, min_chunk_size=5)

    for chunk in chunks:
        assert "text" in chunk
        assert "section" in chunk
        assert "size" in chunk
        assert "chunk_index" in chunk
        assert isinstance(chunk["chunk_index"], int)


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
