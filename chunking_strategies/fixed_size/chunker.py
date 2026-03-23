"""
Fixed-size chunking functions.

This module provides functions to chunk text data into fixed-size pieces
based on character count or token count.
"""

from typing import List, Optional


def chunk_by_characters(
    text: str,
    chunk_size: int = 1000,
    overlap: int = 200
) -> List[str]:
    """
    Split text into fixed-size chunks based on character count.

    Args:
        text: Input text from PyPDF or other sources
        chunk_size: Maximum number of characters per chunk
        overlap: Number of characters to overlap between chunks

    Returns:
        List of text chunks
    """
    if not text:
        return []

    chunks = []
    start = 0
    text_length = len(text)

    while start < text_length:
        end = start + chunk_size
        chunk = text[start:end]
        chunks.append(chunk)
        start += chunk_size - overlap

    return chunks


def chunk_by_tokens(
    text: str,
    chunk_size: int = 512,
    overlap: int = 50,
    encoding: str = "cl100k_base"
) -> List[str]:
    """
    Split text into fixed-size chunks based on token count.

    Args:
        text: Input text from PyPDF or other sources
        chunk_size: Maximum number of tokens per chunk
        overlap: Number of tokens to overlap between chunks
        encoding: Tokenizer encoding to use (default: cl100k_base for GPT-4)

    Returns:
        List of text chunks
    """
    try:
        import tiktoken
    except ImportError:
        raise ImportError(
            "tiktoken is required for token-based chunking. "
            "Install it with: pip install tiktoken"
        )

    if not text:
        return []

    encoder = tiktoken.get_encoding(encoding)
    tokens = encoder.encode(text)

    chunks = []
    start = 0

    while start < len(tokens):
        end = start + chunk_size
        chunk_tokens = tokens[start:end]
        chunk_text = encoder.decode(chunk_tokens)
        chunks.append(chunk_text)
        start += chunk_size - overlap

    return chunks


def fixed_size_chunker(
    data: str,
    method: str = "characters",
    chunk_size: int = 1000,
    overlap: int = 200,
    **kwargs
) -> List[str]:
    """
    Main entry point for fixed-size chunking.

    Args:
        data: Input text data (from PyPDF extraction)
        method: Chunking method - "characters" or "tokens"
        chunk_size: Size of each chunk
        overlap: Overlap between consecutive chunks
        **kwargs: Additional arguments for specific methods

    Returns:
        List of text chunks

    Example:
        >>> from pypdf import PdfReader
        >>> reader = PdfReader("document.pdf")
        >>> text = "".join(page.extract_text() for page in reader.pages)
        >>> chunks = fixed_size_chunker(text, method="characters", chunk_size=1000)
    """
    if method == "characters":
        return chunk_by_characters(data, chunk_size, overlap)
    elif method == "tokens":
        encoding = kwargs.get("encoding", "cl100k_base")
        return chunk_by_tokens(data, chunk_size, overlap, encoding)
    else:
        raise ValueError(f"Unknown method: {method}. Use 'characters' or 'tokens'")
