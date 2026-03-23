"""
Metadata-rich chunking functions.

This module provides chunking that preserves extensive metadata including
page numbers, sections, headings, subheadings, and document structure.
"""

from typing import List, Dict, Any, Optional, Tuple
import re
from dataclasses import dataclass, asdict


@dataclass
class ChunkMetadata:
    """Metadata for a text chunk."""
    chunk_id: int
    text: str
    page_start: int
    page_end: int
    total_pages: int
    section: Optional[str] = None
    heading: Optional[str] = None
    subheading: Optional[str] = None
    char_start: int = 0
    char_end: int = 0
    chunk_size: int = 0
    prev_chunk_id: Optional[int] = None
    next_chunk_id: Optional[int] = None
    document_title: Optional[str] = None
    paragraph_index: Optional[int] = None

    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary."""
        return asdict(self)


def extract_document_structure(text: str) -> Dict[str, List[Tuple[str, int]]]:
    """
    Extract document structure (headings, subheadings, sections).

    Args:
        text: Input text

    Returns:
        Dictionary with headings and their positions
    """
    structure = {
        "main_headings": [],
        "subheadings": [],
        "sections": []
    }

    # Patterns for different heading levels
    patterns = {
        "main_headings": [
            r'^#{1,2}\s+(.+)$',  # Markdown H1, H2
            r'^[A-Z][A-Z\s]+$',  # ALL CAPS
            r'^Chapter\s+\d+[:.]?\s*(.*)$',  # Chapter headings
            r'^\d+\.\s+([A-Z].+)$',  # 1. Title
        ],
        "subheadings": [
            r'^#{3,4}\s+(.+)$',  # Markdown H3, H4
            r'^\d+\.\d+\s+(.+)$',  # 1.1 Subsection
            r'^[A-Z][a-z]+(?:\s+[A-Z][a-z]+)*$',  # Title Case
        ],
        "sections": [
            r'^Section\s+\d+[:.]?\s*(.*)$',
            r'^Part\s+\d+[:.]?\s*(.*)$',
            r'^Article\s+\d+[:.]?\s*(.*)$',
        ]
    }

    lines = text.split('\n')

    for line_idx, line in enumerate(lines):
        line_stripped = line.strip()

        if not line_stripped or len(line_stripped) < 3:
            continue

        # Check each pattern type
        for heading_type, pattern_list in patterns.items():
            for pattern in pattern_list:
                match = re.match(pattern, line_stripped, re.MULTILINE)
                if match:
                    # Store heading and its character position
                    char_pos = sum(len(l) + 1 for l in lines[:line_idx])
                    heading_text = match.group(1) if match.lastindex else line_stripped
                    structure[heading_type].append((heading_text.strip(), char_pos))
                    break

    return structure


def chunk_with_metadata(
    pdf_path: str,
    chunk_size: int = 1000,
    overlap: int = 200,
    extract_title: bool = True
) -> List[ChunkMetadata]:
    """
    Chunk PDF with comprehensive metadata preservation.

    Args:
        pdf_path: Path to PDF file
        chunk_size: Maximum chunk size in characters
        overlap: Overlap between chunks
        extract_title: Try to extract document title

    Returns:
        List of chunks with full metadata

    Example:
        >>> chunks = chunk_with_metadata("document.pdf", chunk_size=1000)
        >>> for chunk in chunks:
        ...     print(f"Page {chunk.page_start}-{chunk.page_end}")
        ...     print(f"Section: {chunk.section}")
        ...     print(f"Heading: {chunk.heading}")
    """
    try:
        from pypdf import PdfReader
    except ImportError:
        raise ImportError("pypdf required. Install: pip install pypdf")

    reader = PdfReader(pdf_path)
    total_pages = len(reader.pages)

    # Extract document title
    document_title = None
    if extract_title:
        metadata = reader.metadata
        if metadata and metadata.title:
            document_title = metadata.title

    # Extract text with page boundaries
    page_texts = []
    page_boundaries = [0]  # Character positions where each page starts

    for page in reader.pages:
        page_text = page.extract_text()
        page_texts.append(page_text)
        page_boundaries.append(page_boundaries[-1] + len(page_text))

    # Combine all text
    full_text = "".join(page_texts)

    # Extract document structure
    structure = extract_document_structure(full_text)

    # Create chunks
    chunks = []
    chunk_id = 0
    start = 0

    while start < len(full_text):
        end = min(start + chunk_size, len(full_text))

        # Extract chunk text
        chunk_text = full_text[start:end]

        # Find page numbers for this chunk
        page_start = _find_page_number(start, page_boundaries)
        page_end = _find_page_number(end - 1, page_boundaries)

        # Find relevant headings/sections
        section, heading, subheading = _find_headings_for_range(
            start, end, structure
        )

        # Create metadata
        metadata = ChunkMetadata(
            chunk_id=chunk_id,
            text=chunk_text,
            page_start=page_start,
            page_end=page_end,
            total_pages=total_pages,
            section=section,
            heading=heading,
            subheading=subheading,
            char_start=start,
            char_end=end,
            chunk_size=len(chunk_text),
            prev_chunk_id=chunk_id - 1 if chunk_id > 0 else None,
            next_chunk_id=chunk_id + 1,
            document_title=document_title
        )

        chunks.append(metadata)

        # Move to next chunk
        start += chunk_size - overlap
        chunk_id += 1

    # Fix last chunk's next_chunk_id
    if chunks:
        chunks[-1].next_chunk_id = None

    return chunks


def _find_page_number(char_position: int, page_boundaries: List[int]) -> int:
    """Find which page a character position belongs to."""
    for i in range(len(page_boundaries) - 1):
        if page_boundaries[i] <= char_position < page_boundaries[i + 1]:
            return i + 1
    return len(page_boundaries) - 1


def _find_headings_for_range(
    start: int,
    end: int,
    structure: Dict[str, List[Tuple[str, int]]]
) -> Tuple[Optional[str], Optional[str], Optional[str]]:
    """
    Find the most relevant section, heading, and subheading for a text range.

    Args:
        start: Start character position
        end: End character position
        structure: Document structure from extract_document_structure

    Returns:
        Tuple of (section, heading, subheading)
    """
    section = None
    heading = None
    subheading = None

    # Find the most recent section before this range
    for section_text, pos in reversed(structure["sections"]):
        if pos <= start:
            section = section_text
            break

    # Find the most recent main heading
    for heading_text, pos in reversed(structure["main_headings"]):
        if pos <= start:
            heading = heading_text
            break

    # Find the most recent subheading
    for subheading_text, pos in reversed(structure["subheadings"]):
        if pos <= start:
            subheading = subheading_text
            break

    return section, heading, subheading


def metadata_rich_chunker(
    data: str,
    chunk_size: int = 1000,
    overlap: int = 200,
    method: str = "auto",
    extract_structure: bool = True
) -> List[Dict[str, Any]]:
    """
    Main entry point for metadata-rich chunking.

    Args:
        data: PDF path or extracted text
        chunk_size: Maximum chunk size
        overlap: Overlap between chunks
        method: "auto" (detect), "pdf" (from PDF), or "text" (from text)
        extract_structure: Extract headings and sections

    Returns:
        List of chunks with metadata as dictionaries

    Example:
        >>> # From PDF
        >>> chunks = metadata_rich_chunker("document.pdf", chunk_size=1000)

        >>> # From text
        >>> from pypdf import PdfReader
        >>> reader = PdfReader("doc.pdf")
        >>> text = "".join(page.extract_text() for page in reader.pages)
        >>> chunks = metadata_rich_chunker(text, method="text")

        >>> # Access metadata
        >>> for chunk in chunks:
        ...     print(f"Chunk {chunk['chunk_id']}")
        ...     print(f"Pages: {chunk['page_start']}-{chunk['page_end']}")
        ...     print(f"Section: {chunk['section']}")
        ...     print(f"Text: {chunk['text'][:100]}...")
    """
    # Auto-detect if data is a PDF path or text
    if method == "auto":
        if isinstance(data, str) and data.endswith('.pdf'):
            method = "pdf"
        else:
            method = "text"

    if method == "pdf":
        chunks = chunk_with_metadata(data, chunk_size, overlap)
        return [chunk.to_dict() for chunk in chunks]

    elif method == "text":
        # For plain text, we don't have page information
        structure = extract_document_structure(data) if extract_structure else {}

        chunks = []
        chunk_id = 0
        start = 0

        while start < len(data):
            end = min(start + chunk_size, len(data))
            chunk_text = data[start:end]

            # Find headings
            section, heading, subheading = _find_headings_for_range(
                start, end, structure
            ) if extract_structure else (None, None, None)

            chunk = {
                "chunk_id": chunk_id,
                "text": chunk_text,
                "page_start": None,
                "page_end": None,
                "total_pages": None,
                "section": section,
                "heading": heading,
                "subheading": subheading,
                "char_start": start,
                "char_end": end,
                "chunk_size": len(chunk_text),
                "prev_chunk_id": chunk_id - 1 if chunk_id > 0 else None,
                "next_chunk_id": chunk_id + 1,
                "document_title": None
            }

            chunks.append(chunk)

            start += chunk_size - overlap
            chunk_id += 1

        # Fix last chunk
        if chunks:
            chunks[-1]["next_chunk_id"] = None

        return chunks

    else:
        raise ValueError(f"Unknown method: {method}. Use 'auto', 'pdf', or 'text'")
