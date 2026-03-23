"""
Recursive chunking functions.

This module provides functions to recursively chunk text data using
hierarchical separators (paragraphs, sentences, words).
"""

from typing import List, Optional


DEFAULT_SEPARATORS = [
    "\n\n",  # Paragraphs
    "\n",    # Lines
    ". ",    # Sentences
    "? ",
    "! ",
    "; ",
    ", ",    # Clauses
    " ",     # Words
    ""       # Characters
]


def chunk_by_separators(
    text: str,
    separators: Optional[List[str]] = None,
    chunk_size: int = 1000,
    overlap: int = 200,
    keep_separator: bool = True
) -> List[str]:
    """
    Recursively split text using hierarchical separators.

    Args:
        text: Input text from PyPDF or other sources
        separators: List of separators to use (from highest to lowest priority)
        chunk_size: Maximum size of each chunk in characters
        overlap: Number of characters to overlap between chunks
        keep_separator: Whether to keep separators in the chunks

    Returns:
        List of text chunks
    """
    if separators is None:
        separators = DEFAULT_SEPARATORS

    if not text:
        return []

    if len(text) <= chunk_size:
        return [text]

    # Try each separator in order
    for i, separator in enumerate(separators):
        if separator == "":
            # Base case: split by characters
            return _split_with_overlap(text, chunk_size, overlap)

        if separator in text:
            splits = text.split(separator)

            # Reconstruct with separator if needed
            if keep_separator and separator:
                splits = [
                    split + separator if j < len(splits) - 1 else split
                    for j, split in enumerate(splits)
                ]

            # Merge splits into chunks
            chunks = []
            current_chunk = ""

            for split in splits:
                if len(current_chunk) + len(split) <= chunk_size:
                    current_chunk += split
                else:
                    if current_chunk:
                        chunks.append(current_chunk)

                    # If split is too large, recursively chunk it
                    if len(split) > chunk_size:
                        sub_chunks = chunk_by_separators(
                            split,
                            separators[i + 1:],
                            chunk_size,
                            overlap,
                            keep_separator
                        )
                        chunks.extend(sub_chunks)
                        current_chunk = ""
                    else:
                        current_chunk = split

            if current_chunk:
                chunks.append(current_chunk)

            # Add overlap between chunks
            if overlap > 0 and len(chunks) > 1:
                chunks = _add_overlap(chunks, overlap)

            return chunks

    # Fallback: split by characters
    return _split_with_overlap(text, chunk_size, overlap)


def _split_with_overlap(text: str, chunk_size: int, overlap: int) -> List[str]:
    """Split text with overlap."""
    chunks = []
    start = 0

    while start < len(text):
        end = start + chunk_size
        chunks.append(text[start:end])
        start += chunk_size - overlap

    return chunks


def _add_overlap(chunks: List[str], overlap: int) -> List[str]:
    """Add overlap between consecutive chunks."""
    if len(chunks) <= 1:
        return chunks

    overlapped = [chunks[0]]

    for i in range(1, len(chunks)):
        # Get overlap from previous chunk
        prev_overlap = chunks[i - 1][-overlap:] if len(chunks[i - 1]) >= overlap else chunks[i - 1]
        overlapped.append(prev_overlap + chunks[i])

    return overlapped


def recursive_chunker(
    data: str,
    chunk_size: int = 1000,
    overlap: int = 200,
    separators: Optional[List[str]] = None,
    keep_separator: bool = True
) -> List[str]:
    """
    Main entry point for recursive chunking.

    Args:
        data: Input text data (from PyPDF extraction)
        chunk_size: Maximum size of each chunk in characters
        overlap: Number of characters to overlap between chunks
        separators: Custom list of separators (uses defaults if None)
        keep_separator: Whether to preserve separators in chunks

    Returns:
        List of text chunks

    Example:
        >>> from pypdf import PdfReader
        >>> reader = PdfReader("document.pdf")
        >>> text = "".join(page.extract_text() for page in reader.pages)
        >>> chunks = recursive_chunker(text, chunk_size=1000, overlap=200)
    """
    return chunk_by_separators(
        data,
        separators=separators,
        chunk_size=chunk_size,
        overlap=overlap,
        keep_separator=keep_separator
    )
