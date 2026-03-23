"""
Table-specific chunking functions.

This module provides specialized functions for detecting, extracting,
and chunking tables from PDF documents.
"""

from typing import List, Dict, Any, Optional
import re


def extract_and_chunk_tables(
    pdf_path: str,
    include_context: bool = True,
    context_size: int = 200,
    table_format: str = "markdown"
) -> List[Dict[str, Any]]:
    """
    Extract tables from PDF and create focused chunks.

    Args:
        pdf_path: Path to PDF file
        include_context: Include surrounding text context
        context_size: Number of characters of context to include
        table_format: Format for table output - "markdown", "csv", "dict"

    Returns:
        List of chunks, each containing a table and optional context
    """
    try:
        import pdfplumber
    except ImportError:
        raise ImportError(
            "pdfplumber is required for table extraction. "
            "Install with: pip install pdfplumber"
        )

    chunks = []

    with pdfplumber.open(pdf_path) as pdf:
        for page_num, page in enumerate(pdf.pages, 1):
            # Extract tables
            tables = page.extract_tables()

            if not tables:
                continue

            # Get page text for context
            page_text = page.extract_text() if include_context else ""

            for table_idx, table in enumerate(tables):
                # Convert table to desired format
                formatted_table = _format_table(table, table_format)

                # Find context around table
                context_before = ""
                context_after = ""

                if include_context and page_text:
                    # Simple heuristic: get text before and after
                    # In practice, you'd want more sophisticated table detection
                    context_before = page_text[:context_size]
                    context_after = page_text[-context_size:]

                chunk = {
                    "type": "table",
                    "page": page_num,
                    "table_index": table_idx,
                    "table_data": formatted_table,
                    "raw_table": table,
                    "context_before": context_before,
                    "context_after": context_after,
                    "num_rows": len(table),
                    "num_cols": len(table[0]) if table else 0
                }

                chunks.append(chunk)

    return chunks


def _format_table(table: List[List[str]], format_type: str) -> str:
    """
    Format table data in specified format.

    Args:
        table: Table as list of lists
        format_type: "markdown", "csv", or "dict"

    Returns:
        Formatted table string or structure
    """
    if not table:
        return ""

    if format_type == "markdown":
        return _table_to_markdown(table)
    elif format_type == "csv":
        return _table_to_csv(table)
    elif format_type == "dict":
        return _table_to_dict(table)
    else:
        return str(table)


def _table_to_markdown(table: List[List[str]]) -> str:
    """Convert table to Markdown format."""
    if not table:
        return ""

    lines = []

    # Header row
    header = table[0]
    lines.append("| " + " | ".join(str(cell or "") for cell in header) + " |")
    lines.append("| " + " | ".join("---" for _ in header) + " |")

    # Data rows
    for row in table[1:]:
        lines.append("| " + " | ".join(str(cell or "") for cell in row) + " |")

    return "\n".join(lines)


def _table_to_csv(table: List[List[str]]) -> str:
    """Convert table to CSV format."""
    import csv
    from io import StringIO

    output = StringIO()
    writer = csv.writer(output)

    for row in table:
        writer.writerow([cell or "" for cell in row])

    return output.getvalue()


def _table_to_dict(table: List[List[str]]) -> List[Dict[str, Any]]:
    """Convert table to list of dictionaries."""
    if not table or len(table) < 2:
        return []

    headers = table[0]
    rows = []

    for row in table[1:]:
        row_dict = {}
        for i, header in enumerate(headers):
            row_dict[header] = row[i] if i < len(row) else None
        rows.append(row_dict)

    return rows


def detect_table_in_text(text: str) -> List[Dict[str, Any]]:
    """
    Detect table-like structures in plain text.

    Args:
        text: Input text that may contain tables

    Returns:
        List of detected tables with their positions
    """
    tables = []

    # Pattern for tables with | separators (Markdown-style)
    markdown_pattern = r'(\|[^\n]+\|\n)+'
    matches = re.finditer(markdown_pattern, text)

    for match in matches:
        table_text = match.group()
        lines = [line.strip() for line in table_text.split('\n') if line.strip()]

        tables.append({
            "type": "markdown_table",
            "text": table_text,
            "start": match.start(),
            "end": match.end(),
            "num_rows": len(lines)
        })

    # Pattern for whitespace-separated tables
    # (consecutive lines with multiple spaces)
    lines = text.split('\n')
    current_table = []
    table_start = 0

    for i, line in enumerate(lines):
        # Check if line looks like a table row (has multiple consecutive spaces)
        if re.search(r'\s{2,}', line) and line.strip():
            if not current_table:
                table_start = text.find(line)
            current_table.append(line)
        else:
            if len(current_table) >= 3:  # At least 3 rows to be considered a table
                table_text = '\n'.join(current_table)
                tables.append({
                    "type": "whitespace_table",
                    "text": table_text,
                    "start": table_start,
                    "end": table_start + len(table_text),
                    "num_rows": len(current_table)
                })
            current_table = []

    return tables


def table_chunker(
    data: str,
    include_context: bool = True,
    context_size: int = 200,
    table_format: str = "markdown",
    detect_text_tables: bool = False
) -> List[Dict[str, Any]]:
    """
    Main entry point for table-focused chunking.

    Args:
        data: Either PDF path or extracted text
        include_context: Include text context around tables
        context_size: Characters of context to include
        table_format: Format for table output
        detect_text_tables: Also detect table-like text structures

    Returns:
        List of chunks focused on tables

    Example:
        # Extract tables from PDF
        >>> chunks = table_chunker(
        ...     "report.pdf",
        ...     include_context=True,
        ...     table_format="markdown"
        ... )
        >>> for chunk in chunks:
        ...     print(f"Table on page {chunk['page']}")
        ...     print(chunk['table_data'])

        # Detect tables in text
        >>> from pypdf import PdfReader
        >>> reader = PdfReader("document.pdf")
        >>> text = "".join(page.extract_text() for page in reader.pages)
        >>> chunks = table_chunker(
        ...     text,
        ...     detect_text_tables=True
        ... )
    """
    # Check if data is a PDF path
    if isinstance(data, str) and data.endswith('.pdf'):
        return extract_and_chunk_tables(
            data,
            include_context=include_context,
            context_size=context_size,
            table_format=table_format
        )

    # Otherwise, treat as text and detect tables
    elif detect_text_tables:
        detected_tables = detect_table_in_text(data)

        chunks = []
        for table_info in detected_tables:
            chunk = {
                "type": table_info["type"],
                "table_data": table_info["text"],
                "position": (table_info["start"], table_info["end"]),
                "num_rows": table_info["num_rows"]
            }

            if include_context:
                start = max(0, table_info["start"] - context_size)
                end = min(len(data), table_info["end"] + context_size)
                chunk["context_before"] = data[start:table_info["start"]]
                chunk["context_after"] = data[table_info["end"]:end]

            chunks.append(chunk)

        return chunks

    else:
        raise ValueError(
            "Data must be a PDF path or detect_text_tables must be True for text input"
        )
