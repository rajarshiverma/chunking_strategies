"""Tests for fixed-size chunking module."""

import pytest
from chunker import chunk_by_characters, chunk_by_tokens, fixed_size_chunker


def test_chunk_by_characters():
    """Test character-based chunking."""
    text = "A" * 1000 + "B" * 1000
    chunks = chunk_by_characters(text, chunk_size=500, overlap=100)

    assert len(chunks) > 0
    assert all(len(chunk) <= 500 for chunk in chunks)
    # Check overlap
    assert chunks[0][-100:] == chunks[1][:100]


def test_chunk_by_characters_empty():
    """Test character-based chunking with empty input."""
    chunks = chunk_by_characters("", chunk_size=500)
    assert chunks == []


def test_chunk_by_tokens():
    """Test token-based chunking."""
    text = "This is a test sentence. " * 100
    chunks = chunk_by_tokens(text, chunk_size=50, overlap=10)

    assert len(chunks) > 0
    assert all(isinstance(chunk, str) for chunk in chunks)


def test_fixed_size_chunker_characters():
    """Test main chunker with character method."""
    text = "Test text " * 200
    chunks = fixed_size_chunker(text, method="characters", chunk_size=100, overlap=20)

    assert len(chunks) > 0
    assert all(len(chunk) <= 100 for chunk in chunks)


def test_fixed_size_chunker_tokens():
    """Test main chunker with token method."""
    text = "Test text " * 200
    chunks = fixed_size_chunker(text, method="tokens", chunk_size=50, overlap=10)

    assert len(chunks) > 0


def test_fixed_size_chunker_invalid_method():
    """Test main chunker with invalid method."""
    with pytest.raises(ValueError):
        fixed_size_chunker("test", method="invalid")


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
