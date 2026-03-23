"""Tests for metadata-rich chunking module."""

import pytest
from chunker import (
    metadata_rich_chunker,
    extract_document_structure,
    _find_page_number,
    _find_headings_for_range,
    ChunkMetadata
)


def test_extract_document_structure():
    """Test document structure extraction."""
    text = """
# Main Heading

Some content here.

## Subheading

More content.

Chapter 1: Introduction

Section content.
"""

    structure = extract_document_structure(text)

    assert len(structure["main_headings"]) > 0
    assert len(structure["subheadings"]) > 0


def test_extract_structure_numbered_sections():
    """Test extraction of numbered sections."""
    text = """
1. Introduction

This is the introduction.

1.1 Background

Background information.
"""

    structure = extract_document_structure(text)

    # Should detect main heading and subheading
    assert any("Introduction" in h[0] for h in structure["main_headings"])


def test_find_page_number():
    """Test page number finding."""
    page_boundaries = [0, 100, 250, 400]

    assert _find_page_number(50, page_boundaries) == 1
    assert _find_page_number(150, page_boundaries) == 2
    assert _find_page_number(300, page_boundaries) == 3


def test_find_headings_for_range():
    """Test finding headings for a text range."""
    structure = {
        "sections": [("Section 1", 0), ("Section 2", 200)],
        "main_headings": [("Heading 1", 50), ("Heading 2", 250)],
        "subheadings": [("Sub 1", 100)]
    }

    # Range in first section
    section, heading, subheading = _find_headings_for_range(150, 180, structure)

    assert section == "Section 1"
    assert heading == "Heading 1"
    assert subheading == "Sub 1"


def test_metadata_rich_chunker_text():
    """Test metadata-rich chunking with text input."""
    text = """
# Introduction

This is the introduction section with some content.

## Background

Background information goes here.

# Methods

Methods section.
""" * 10  # Make it longer

    chunks = metadata_rich_chunker(
        text,
        method="text",
        chunk_size=200,
        overlap=50
    )

    assert len(chunks) > 0
    assert all("chunk_id" in chunk for chunk in chunks)
    assert all("text" in chunk for chunk in chunks)
    assert all("char_start" in chunk for chunk in chunks)


def test_chunk_metadata_structure():
    """Test that chunks have expected metadata structure."""
    text = "# Heading\n\nContent here. " * 100

    chunks = metadata_rich_chunker(text, method="text", chunk_size=200)

    for chunk in chunks:
        # Check required fields
        assert "chunk_id" in chunk
        assert "text" in chunk
        assert "char_start" in chunk
        assert "char_end" in chunk
        assert "chunk_size" in chunk
        assert "prev_chunk_id" in chunk
        assert "next_chunk_id" in chunk


def test_chunk_relationships():
    """Test prev/next chunk relationships."""
    text = "Content " * 500

    chunks = metadata_rich_chunker(text, method="text", chunk_size=100)

    # First chunk
    assert chunks[0]["prev_chunk_id"] is None
    assert chunks[0]["next_chunk_id"] == 1

    # Middle chunk
    if len(chunks) > 2:
        mid = len(chunks) // 2
        assert chunks[mid]["prev_chunk_id"] == mid - 1
        assert chunks[mid]["next_chunk_id"] == mid + 1

    # Last chunk
    assert chunks[-1]["next_chunk_id"] is None
    assert chunks[-1]["prev_chunk_id"] == len(chunks) - 2


def test_chunk_positions():
    """Test that chunk positions are correctly tracked."""
    text = "A" * 1000

    chunks = metadata_rich_chunker(text, method="text", chunk_size=200, overlap=50)

    # Check positions are sequential
    for i, chunk in enumerate(chunks):
        assert chunk["char_start"] >= 0
        assert chunk["char_end"] <= len(text)
        assert chunk["char_end"] > chunk["char_start"]
        assert chunk["chunk_size"] == len(chunk["text"])


def test_heading_detection():
    """Test that headings are detected and assigned."""
    text = """
# Main Title

Content under main title.

## Subsection

Subsection content.
"""

    chunks = metadata_rich_chunker(
        text,
        method="text",
        chunk_size=100,
        extract_structure=True
    )

    # At least some chunks should have headings
    headings = [c["heading"] for c in chunks if c["heading"]]
    assert len(headings) > 0


def test_chunk_metadata_dataclass():
    """Test ChunkMetadata dataclass."""
    metadata = ChunkMetadata(
        chunk_id=0,
        text="Test text",
        page_start=1,
        page_end=1,
        total_pages=10,
        section="Introduction",
        heading="Main Heading"
    )

    # Test to_dict conversion
    chunk_dict = metadata.to_dict()

    assert chunk_dict["chunk_id"] == 0
    assert chunk_dict["text"] == "Test text"
    assert chunk_dict["section"] == "Introduction"


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
