"""
Docling-based chunking functions.

This module uses Docling to parse and chunk documents with rich structure
preservation, including tables, images, and layout information.
"""

from typing import List, Dict, Any, Optional
from pathlib import Path


def chunk_with_docling(
    pdf_path: str,
    chunk_size: int = 1000,
    preserve_structure: bool = True,
    extract_tables: bool = True,
    extract_images: bool = False
) -> List[Dict[str, Any]]:
    """
    Chunk PDF using Docling for advanced document understanding.

    Args:
        pdf_path: Path to PDF file
        chunk_size: Target chunk size in characters
        preserve_structure: Preserve document structure in chunks
        extract_tables: Extract and preserve table structures
        extract_images: Extract and include image references

    Returns:
        List of chunks with text, structure, and metadata
    """
    try:
        from docling.document_converter import DocumentConverter
    except ImportError:
        raise ImportError(
            "docling is required for this chunker. "
            "Install with: pip install docling"
        )

    # Initialize converter
    converter = DocumentConverter()

    # Convert document
    result = converter.convert(pdf_path)

    chunks = []
    current_chunk = {
        "text": "",
        "elements": [],
        "tables": [],
        "metadata": {}
    }
    current_size = 0

    # Process document elements
    for element in result.document.iterate_items():
        element_text = element.text if hasattr(element, 'text') else str(element)
        element_type = element.label if hasattr(element, 'label') else "text"

        # Handle tables separately
        if extract_tables and element_type == "table":
            table_data = _extract_table_data(element)

            if current_chunk["text"] and current_size >= chunk_size:
                chunks.append(current_chunk.copy())
                current_chunk = {
                    "text": "",
                    "elements": [],
                    "tables": [],
                    "metadata": {}
                }
                current_size = 0

            current_chunk["tables"].append(table_data)
            current_chunk["text"] += f"\n[TABLE: {table_data.get('caption', 'Untitled')}]\n"
            current_size += len(element_text)

        # Handle regular text
        else:
            if preserve_structure:
                current_chunk["elements"].append({
                    "type": element_type,
                    "text": element_text
                })

            current_chunk["text"] += element_text + "\n"
            current_size += len(element_text)

            # Check if we should split
            if current_size >= chunk_size:
                chunks.append(current_chunk.copy())
                current_chunk = {
                    "text": "",
                    "elements": [],
                    "tables": [],
                    "metadata": {}
                }
                current_size = 0

    # Add remaining chunk
    if current_chunk["text"]:
        chunks.append(current_chunk)

    # Add chunk indices
    for i, chunk in enumerate(chunks):
        chunk["chunk_index"] = i
        chunk["total_chunks"] = len(chunks)

    return chunks


def _extract_table_data(table_element) -> Dict[str, Any]:
    """
    Extract table data from Docling table element.

    Args:
        table_element: Docling table element

    Returns:
        Dictionary with table data
    """
    table_data = {
        "type": "table",
        "caption": getattr(table_element, 'caption', None),
        "rows": [],
        "text": ""
    }

    # Try to extract table structure
    if hasattr(table_element, 'to_dataframe'):
        try:
            df = table_element.to_dataframe()
            table_data["rows"] = df.to_dict('records')
            table_data["text"] = df.to_string()
        except Exception:
            table_data["text"] = str(table_element)
    else:
        table_data["text"] = str(table_element)

    return table_data


def docling_chunker(
    data: str,
    chunk_size: int = 1000,
    preserve_structure: bool = True,
    extract_tables: bool = True,
    extract_images: bool = False
) -> List[Dict[str, Any]]:
    """
    Main entry point for Docling-based chunking.

    Args:
        data: PDF file path
        chunk_size: Target size for each chunk
        preserve_structure: Keep document structure information
        extract_tables: Extract and preserve tables
        extract_images: Extract image references

    Returns:
        List of structured chunks with metadata

    Example:
        >>> chunks = docling_chunker(
        ...     "document.pdf",
        ...     chunk_size=1500,
        ...     extract_tables=True
        ... )
        >>> for chunk in chunks:
        ...     print(f"Chunk {chunk['chunk_index']}: {len(chunk['tables'])} tables")
        ...     print(chunk['text'][:100])

    Notes:
        - Docling provides better structure understanding than PyPDF
        - Tables are extracted with their structure preserved
        - Document layout and formatting are maintained
        - Suitable for complex documents with mixed content
    """
    if not Path(data).exists():
        raise FileNotFoundError(f"PDF file not found: {data}")

    return chunk_with_docling(
        data,
        chunk_size=chunk_size,
        preserve_structure=preserve_structure,
        extract_tables=extract_tables,
        extract_images=extract_images
    )
