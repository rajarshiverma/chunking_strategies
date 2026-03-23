"""
Standalone Table Extraction Functions

Copy-paste these functions directly into your project!
Requires: pip install pdfplumber
"""

from typing import List, Dict, Any
import csv
from io import StringIO


def extract_tables_from_pdf(
    pdf_path: str,
    include_context: bool = True,
    context_size: int = 200,
    table_format: str = "markdown"
) -> List[Dict[str, Any]]:
    """
    Extract all tables from a PDF file.

    Args:
        pdf_path: Path to PDF file
        include_context: Include surrounding text
        context_size: Characters of context to include
        table_format: "markdown", "csv", or "dict"

    Returns:
        List of table chunks with metadata

    Example:
        >>> tables = extract_tables_from_pdf("report.pdf", table_format="markdown")
        >>> for table in tables:
        ...     print(f"Page {table['page']}: {table['table_data']}")
    """
    try:
        import pdfplumber
    except ImportError:
        raise ImportError("Required: pip install pdfplumber")

    chunks = []

    with pdfplumber.open(pdf_path) as pdf:
        for page_num, page in enumerate(pdf.pages, 1):
            tables = page.extract_tables()

            if not tables:
                continue

            page_text = page.extract_text() if include_context else ""

            for table_idx, table in enumerate(tables):
                # Format table
                if table_format == "markdown":
                    formatted = _table_to_markdown(table)
                elif table_format == "csv":
                    formatted = _table_to_csv(table)
                elif table_format == "dict":
                    formatted = _table_to_dict(table)
                else:
                    formatted = str(table)

                # Get context
                context_before = page_text[:context_size] if include_context and page_text else ""
                context_after = page_text[-context_size:] if include_context and page_text else ""

                chunks.append({
                    "type": "table",
                    "page": page_num,
                    "table_index": table_idx,
                    "table_data": formatted,
                    "raw_table": table,
                    "context_before": context_before,
                    "context_after": context_after,
                    "num_rows": len(table),
                    "num_cols": len(table[0]) if table else 0
                })

    return chunks


def _table_to_markdown(table: List[List[str]]) -> str:
    """Convert table to Markdown format."""
    if not table:
        return ""

    lines = []
    header = table[0]
    lines.append("| " + " | ".join(str(cell or "") for cell in header) + " |")
    lines.append("| " + " | ".join("---" for _ in header) + " |")

    for row in table[1:]:
        lines.append("| " + " | ".join(str(cell or "") for cell in row) + " |")

    return "\n".join(lines)


def _table_to_csv(table: List[List[str]]) -> str:
    """Convert table to CSV format."""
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


# Example usage:
if __name__ == "__main__":
    pdf_path = "sample.pdf"

    try:
        tables = extract_tables_from_pdf(pdf_path, table_format="markdown")
        print(f"Found {len(tables)} tables")

        for table in tables:
            print(f"\n=== Table on page {table['page']} ===")
            print(f"Size: {table['num_rows']} × {table['num_cols']}")
            print(table['table_data'][:200])
    except ImportError as e:
        print(f"Install dependencies: {e}")
    except FileNotFoundError:
        print(f"PDF file not found: {pdf_path}")
