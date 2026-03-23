"""Tests for recursive chunking module."""

import pytest
from chunker import recursive_chunker, chunk_by_separators, DEFAULT_SEPARATORS


def test_chunk_by_separators_basic():
    """Test basic separator-based chunking."""
    text = "First paragraph.\n\nSecond paragraph.\n\nThird paragraph."
    chunks = chunk_by_separators(text, chunk_size=50, overlap=10)

    assert len(chunks) > 0
    assert all(isinstance(chunk, str) for chunk in chunks)


def test_chunk_by_separators_respect_boundaries():
    """Test that chunking respects paragraph boundaries."""
    text = "Para 1.\n\nPara 2.\n\nPara 3."
    chunks = chunk_by_separators(text, separators=["\n\n"], chunk_size=100)

    # Should split at paragraph boundaries
    assert any("\n\n" in chunk for chunk in chunks)


def test_chunk_by_separators_empty():
    """Test chunking with empty input."""
    chunks = chunk_by_separators("", chunk_size=100)
    assert chunks == []


def test_chunk_by_separators_small_text():
    """Test chunking with text smaller than chunk size."""
    text = "Small text"
    chunks = chunk_by_separators(text, chunk_size=100)
    assert chunks == [text]


def test_recursive_chunker():
    """Test main recursive chunker function."""
    text = "First sentence. Second sentence.\n\nNew paragraph. Another sentence."
    chunks = recursive_chunker(text, chunk_size=50, overlap=10)

    assert len(chunks) > 0
    assert all(len(chunk) <= 60 for chunk in chunks)  # chunk_size + some overlap


def test_custom_separators():
    """Test chunking with custom separators."""
    text = "Item1|Item2|Item3|Item4"
    chunks = chunk_by_separators(
        text,
        separators=["|", ""],
        chunk_size=10,
        keep_separator=False
    )

    assert len(chunks) > 0


def test_keep_separator():
    """Test that separators are kept when specified."""
    text = "First. Second. Third."
    chunks = chunk_by_separators(
        text,
        separators=[". "],
        chunk_size=20,
        keep_separator=True
    )

    # At least some chunks should contain the separator
    assert any(". " in chunk for chunk in chunks)


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
