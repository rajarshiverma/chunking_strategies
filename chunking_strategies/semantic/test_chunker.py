"""Tests for semantic chunking module."""

import pytest
from chunker import semantic_chunker, chunk_by_similarity, _split_into_sentences


def test_split_into_sentences():
    """Test sentence splitting."""
    text = "First sentence. Second sentence! Third sentence? Fourth."
    sentences = _split_into_sentences(text)

    assert len(sentences) >= 3
    assert all(isinstance(s, str) for s in sentences)


def test_semantic_chunker_empty():
    """Test semantic chunking with empty input."""
    chunks = semantic_chunker("", similarity_threshold=0.5)
    assert chunks == []


def test_semantic_chunker_single_sentence():
    """Test semantic chunking with single sentence."""
    text = "This is a single sentence."
    chunks = semantic_chunker(text, similarity_threshold=0.5)
    assert len(chunks) == 1
    assert chunks[0] == text


@pytest.mark.slow
def test_chunk_by_similarity():
    """Test similarity-based chunking (requires model download)."""
    text = """
    Machine learning is a subset of artificial intelligence.
    It focuses on learning from data.
    Python is a programming language.
    It is widely used in data science.
    The weather today is sunny.
    Tomorrow will be rainy.
    """

    chunks = chunk_by_similarity(
        text,
        similarity_threshold=0.4,
        min_chunk_size=10,
        max_chunk_size=500
    )

    assert len(chunks) > 0
    assert all(isinstance(chunk, str) for chunk in chunks)
    # Should group related sentences
    assert len(chunks) >= 2


@pytest.mark.slow
def test_semantic_chunker_with_threshold():
    """Test semantic chunker with different thresholds."""
    text = "AI is great. ML is useful. Dogs are pets. Cats are animals. " * 5

    # Lower threshold should create more chunks
    chunks_low = semantic_chunker(text, similarity_threshold=0.3, min_chunk_size=10)
    chunks_high = semantic_chunker(text, similarity_threshold=0.7, min_chunk_size=10)

    assert len(chunks_low) >= len(chunks_high)


@pytest.mark.slow
def test_semantic_chunker_max_size():
    """Test that chunks respect max size."""
    text = "This is a test sentence. " * 200

    chunks = semantic_chunker(
        text,
        max_chunk_size=500,
        min_chunk_size=50
    )

    assert all(len(chunk) <= 600 for chunk in chunks)  # Small margin for sentence boundaries


if __name__ == "__main__":
    # Run fast tests by default, mark slow tests with @pytest.mark.slow
    pytest.main([__file__, "-v", "-m", "not slow"])
