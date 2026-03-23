"""
Document-based chunking functions.

This module provides functions to chunk PDF documents based on their structure,
such as pages, sections, or headers.
"""

from typing import List, Dict, Optional, Any
import re


def chunk_by_pages(
    pdf_path: str,
    pages_per_chunk: int = 1,
    extract_metadata: bool = True
) -> List[Dict[str, Any]]:
    """
    Chunk PDF by pages.

    Args:
        pdf_path: Path to PDF file
        pages_per_chunk: Number of pages to include in each chunk
        extract_metadata: Whether to include page numbers and metadata

    Returns:
        List of chunks with text and optional metadata
    """
    try:
        from pypdf import PdfReader
    except ImportError:
        raise ImportError("pypdf is required. Install with: pip install pypdf")

    reader = PdfReader(pdf_path)
    chunks = []

    for i in range(0, len(reader.pages), pages_per_chunk):
        chunk_pages = reader.pages[i:i + pages_per_chunk]
        text = "".join(page.extract_text() for page in chunk_pages)

        if extract_metadata:
            chunk = {
                "text": text,
                "page_range": (i + 1, min(i + pages_per_chunk, len(reader.pages))),
                "total_pages": len(reader.pages),
                "chunk_index": len(chunks)
            }
        else:
            chunk = {"text": text}

        chunks.append(chunk)

    return chunks


def chunk_by_structure(
    text: str,
    header_patterns: Optional[List[str]] = None,
    min_chunk_size: int = 100,
    max_chunk_size: int = 5000
) -> List[Dict[str, Any]]:
    """
    Chunk text based on document structure (headers, sections).

    Args:
        text: Input text from PyPDF
        header_patterns: Regex patterns to identify headers
        min_chunk_size: Minimum chunk size in characters
        max_chunk_size: Maximum chunk size in characters

    Returns:
        List of chunks with text and section information
    """
    if header_patterns is None:
        # Default patterns for common header styles
        header_patterns = [
            r'^#{1,6}\s+.+$',  # Markdown headers
            r'^\d+\.\s+[A-Z].+$',  # 1. Section Title
            r'^[A-Z][A-Z\s]+$',  # ALL CAPS HEADERS
            r'^\d+\.\d+\s+.+$',  # 1.1 Subsection
            r'^Chapter\s+\d+',  # Chapter headers
            r'^Section\s+\d+',  # Section headers
        ]

    if not text:
        return []

    lines = text.split('\n')
    chunks = []
    current_chunk = []
    current_section = None
    current_size = 0

    for line in lines:
        # Check if line is a header
        is_header = any(re.match(pattern, line.strip(), re.MULTILINE) for pattern in header_patterns)

        if is_header and current_chunk and current_size >= min_chunk_size:
            # Save current chunk
            chunk_text = '\n'.join(current_chunk)
            chunks.append({
                "text": chunk_text,
                "section": current_section,
                "size": len(chunk_text),
                "chunk_index": len(chunks)
            })

            # Start new chunk
            current_chunk = [line]
            current_section = line.strip()
            current_size = len(line)

        else:
            current_chunk.append(line)
            current_size += len(line) + 1  # +1 for newline

            if is_header and not current_section:
                current_section = line.strip()

            # Split if chunk is too large
            if current_size > max_chunk_size:
                chunk_text = '\n'.join(current_chunk)
                chunks.append({
                    "text": chunk_text,
                    "section": current_section,
                    "size": len(chunk_text),
                    "chunk_index": len(chunks)
                })
                current_chunk = []
                current_section = None
                current_size = 0

    # Add remaining chunk
    if current_chunk:
        chunk_text = '\n'.join(current_chunk)
        chunks.append({
            "text": chunk_text,
            "section": current_section,
            "size": len(chunk_text),
            "chunk_index": len(chunks)
        })

    return chunks


def document_chunker(
    data: Any,
    method: str = "pages",
    pages_per_chunk: int = 1,
    extract_metadata: bool = True,
    header_patterns: Optional[List[str]] = None,
    min_chunk_size: int = 100,
    max_chunk_size: int = 5000
) -> List[Dict[str, Any]]:
    """
    Main entry point for document-based chunking.

    Args:
        data: Either PDF file path (str) or extracted text (str)
        method: Chunking method - "pages" or "structure"
        pages_per_chunk: Pages per chunk (for "pages" method)
        extract_metadata: Include metadata in chunks
        header_patterns: Custom header patterns (for "structure" method)
        min_chunk_size: Minimum chunk size
        max_chunk_size: Maximum chunk size

    Returns:
        List of chunks with text and metadata

    Examples:
        # Chunk by pages
        >>> chunks = document_chunker(
        ...     "document.pdf",
        ...     method="pages",
        ...     pages_per_chunk=2
        ... )

        # Chunk by structure
        >>> from pypdf import PdfReader
        >>> reader = PdfReader("document.pdf")
        >>> text = "".join(page.extract_text() for page in reader.pages)
        >>> chunks = document_chunker(
        ...     text,
        ...     method="structure",
        ...     max_chunk_size=2000
        ... )
    """
    if method == "pages":
        if not isinstance(data, str) or not data.endswith('.pdf'):
            raise ValueError("For 'pages' method, data must be a PDF file path")
        return chunk_by_pages(data, pages_per_chunk, extract_metadata)

    elif method == "structure":
        if isinstance(data, str) and data.endswith('.pdf'):
            from pypdf import PdfReader
            reader = PdfReader(data)
            text = "".join(page.extract_text() for page in reader.pages)
        else:
            text = data

        return chunk_by_structure(
            text,
            header_patterns=header_patterns,
            min_chunk_size=min_chunk_size,
            max_chunk_size=max_chunk_size
        )

    else:
        raise ValueError(f"Unknown method: {method}. Use 'pages' or 'structure'")
