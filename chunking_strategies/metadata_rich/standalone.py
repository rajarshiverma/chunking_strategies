"""
Standalone Metadata-Rich Chunking Functions

Copy-paste these functions directly into your project!
Only requires: pypdf
"""

from typing import List, Dict, Any, Optional, Tuple
import re


def extract_headings(text: str) -> List[Tuple[str, int]]:
    """
    Extract headings and their positions from text.

    Args:
        text: Input text

    Returns:
        List of (heading_text, char_position) tuples
    """
    headings = []
    patterns = [
        r'^#{1,6}\s+(.+)$',  # Markdown
        r'^[A-Z][A-Z\s]+$',  # ALL CAPS
        r'^\d+\.\s+([A-Z].+)$',  # 1. Title
        r'^Chapter\s+\d+[:.]?\s*(.*)$',  # Chapter
    ]

    lines = text.split('\n')

    for line_idx, line in enumerate(lines):
        line_stripped = line.strip()

        if not line_stripped or len(line_stripped) < 3:
            continue

        for pattern in patterns:
            match = re.match(pattern, line_stripped, re.MULTILINE)
            if match:
                char_pos = sum(len(l) + 1 for l in lines[:line_idx])
                heading_text = match.group(1) if match.lastindex else line_stripped
                headings.append((heading_text.strip(), char_pos))
                break

    return headings


def chunk_with_page_metadata(pdf_path: str, chunk_size: int = 1000, overlap: int = 200) -> List[Dict[str, Any]]:
    """
    Chunk PDF preserving page numbers and headings.

    Args:
        pdf_path: Path to PDF file
        chunk_size: Maximum chunk size
        overlap: Overlap between chunks

    Returns:
        List of chunks with metadata

    Example:
        >>> chunks = chunk_with_page_metadata("doc.pdf", chunk_size=1000)
        >>> for chunk in chunks:
        ...     print(f"Pages {chunk['page_start']}-{chunk['page_end']}")
        ...     print(f"Heading: {chunk['heading']}")
        ...     print(chunk['text'][:100])
    """
    try:
        from pypdf import PdfReader
    except ImportError:
        raise ImportError("Required: pip install pypdf")

    reader = PdfReader(pdf_path)
    total_pages = len(reader.pages)

    # Extract text with page boundaries
    page_texts = []
    page_boundaries = [0]

    for page in reader.pages:
        page_text = page.extract_text()
        page_texts.append(page_text)
        page_boundaries.append(page_boundaries[-1] + len(page_text))

    # Combine text
    full_text = "".join(page_texts)

    # Extract headings
    headings = extract_headings(full_text)

    # Create chunks
    chunks = []
    chunk_id = 0
    start = 0

    while start < len(full_text):
        end = min(start + chunk_size, len(full_text))
        chunk_text = full_text[start:end]

        # Find page numbers
        page_start = _find_page(start, page_boundaries)
        page_end = _find_page(end - 1, page_boundaries)

        # Find most recent heading
        heading = None
        for h_text, h_pos in reversed(headings):
            if h_pos <= start:
                heading = h_text
                break

        chunk = {
            "chunk_id": chunk_id,
            "text": chunk_text,
            "page_start": page_start,
            "page_end": page_end,
            "total_pages": total_pages,
            "heading": heading,
            "char_start": start,
            "char_end": end,
            "chunk_size": len(chunk_text),
        }

        chunks.append(chunk)

        start += chunk_size - overlap
        chunk_id += 1

    return chunks


def _find_page(char_pos: int, boundaries: List[int]) -> int:
    """Find which page a character position belongs to."""
    for i in range(len(boundaries) - 1):
        if boundaries[i] <= char_pos < boundaries[i + 1]:
            return i + 1
    return len(boundaries) - 1


# Example usage:
if __name__ == "__main__":
    pdf_path = "sample.pdf"

    try:
        chunks = chunk_with_page_metadata(pdf_path, chunk_size=1000)

        print(f"Created {len(chunks)} chunks with metadata\n")

        for chunk in chunks[:3]:
            print(f"=== Chunk {chunk['chunk_id']} ===")
            print(f"Pages: {chunk['page_start']}-{chunk['page_end']} of {chunk['total_pages']}")
            print(f"Heading: {chunk['heading']}")
            print(f"Text: {chunk['text'][:100]}...")
            print()

    except FileNotFoundError:
        print(f"PDF not found: {pdf_path}")
    except ImportError:
        print("Install pypdf: pip install pypdf")
