"""
Standalone Fixed-Size Chunking Functions

Copy-paste these functions directly into your project - no package installation needed!
Only requires: pypdf, tiktoken (for token-based chunking)
"""

from typing import List


def chunk_by_characters(text: str, chunk_size: int = 1000, overlap: int = 200) -> List[str]:
    """
    Split text into fixed-size chunks by character count.

    Args:
        text: Input text from PyPDF
        chunk_size: Maximum characters per chunk
        overlap: Characters to overlap between chunks

    Returns:
        List of text chunks

    Example:
        >>> from pypdf import PdfReader
        >>> reader = PdfReader("doc.pdf")
        >>> text = "".join(page.extract_text() for page in reader.pages)
        >>> chunks = chunk_by_characters(text, chunk_size=1000, overlap=200)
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


def chunk_by_tokens(text: str, chunk_size: int = 512, overlap: int = 50, encoding: str = "cl100k_base") -> List[str]:
    """
    Split text into fixed-size chunks by token count.

    Requires: pip install tiktoken

    Args:
        text: Input text from PyPDF
        chunk_size: Maximum tokens per chunk
        overlap: Tokens to overlap between chunks
        encoding: Tokenizer encoding (default: cl100k_base for GPT-4)

    Returns:
        List of text chunks

    Example:
        >>> chunks = chunk_by_tokens(text, chunk_size=512, overlap=50)
    """
    try:
        import tiktoken
    except ImportError:
        raise ImportError("tiktoken required. Install: pip install tiktoken")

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


# Example usage:
if __name__ == "__main__":
    sample_text = "This is a sample text. " * 100

    # Character-based
    chunks = chunk_by_characters(sample_text, chunk_size=200, overlap=50)
    print(f"Created {len(chunks)} character-based chunks")

    # Token-based (requires tiktoken)
    try:
        chunks = chunk_by_tokens(sample_text, chunk_size=100, overlap=20)
        print(f"Created {len(chunks)} token-based chunks")
    except ImportError:
        print("Install tiktoken for token-based chunking")
