"""
Example usage of all chunking strategies.

This file demonstrates how to use each chunking strategy with PyPDF.
"""

from pypdf import PdfReader
from pathlib import Path


def example_fixed_size(pdf_path: str):
    """Example of fixed-size chunking."""
    from chunking_strategies.fixed_size import fixed_size_chunker

    print("\n=== Fixed-Size Chunking Example ===")

    # Extract text
    reader = PdfReader(pdf_path)
    text = "".join(page.extract_text() for page in reader.pages)

    # Chunk by characters
    chunks = fixed_size_chunker(
        text,
        method="characters",
        chunk_size=1000,
        overlap=200
    )

    print(f"Created {len(chunks)} chunks")
    print(f"First chunk ({len(chunks[0])} chars): {chunks[0][:100]}...")


def example_recursive(pdf_path: str):
    """Example of recursive chunking."""
    from chunking_strategies.recursive import recursive_chunker

    print("\n=== Recursive Chunking Example ===")

    reader = PdfReader(pdf_path)
    text = "".join(page.extract_text() for page in reader.pages)

    chunks = recursive_chunker(
        text,
        chunk_size=1000,
        overlap=200
    )

    print(f"Created {len(chunks)} chunks")
    print(f"First chunk: {chunks[0][:100]}...")


def example_semantic(pdf_path: str):
    """Example of semantic chunking."""
    from chunking_strategies.semantic import semantic_chunker

    print("\n=== Semantic Chunking Example ===")

    reader = PdfReader(pdf_path)
    text = "".join(page.extract_text() for page in reader.pages)

    chunks = semantic_chunker(
        text,
        similarity_threshold=0.5,
        max_chunk_size=2000
    )

    print(f"Created {len(chunks)} semantically coherent chunks")
    for i, chunk in enumerate(chunks[:3]):
        print(f"Chunk {i}: {chunk[:100]}...")


def example_document_based(pdf_path: str):
    """Example of document-based chunking."""
    from chunking_strategies.document_based import document_chunker

    print("\n=== Document-Based Chunking Example ===")

    # Chunk by pages
    chunks = document_chunker(
        pdf_path,
        method="pages",
        pages_per_chunk=1
    )

    print(f"Created {len(chunks)} page-based chunks")
    for chunk in chunks[:3]:
        print(f"Pages {chunk['page_range']}: {chunk['text'][:100]}...")

    # Chunk by structure
    reader = PdfReader(pdf_path)
    text = "".join(page.extract_text() for page in reader.pages)

    chunks = document_chunker(
        text,
        method="structure",
        max_chunk_size=2000
    )

    print(f"\nCreated {len(chunks)} structure-based chunks")
    for chunk in chunks[:3]:
        print(f"Section '{chunk['section']}': {chunk['text'][:100]}...")


def example_docling(pdf_path: str):
    """Example of Docling chunking."""
    from chunking_strategies.docling import docling_chunker

    print("\n=== Docling Chunking Example ===")

    chunks = docling_chunker(
        pdf_path,
        chunk_size=1500,
        extract_tables=True
    )

    print(f"Created {len(chunks)} chunks with Docling")
    for chunk in chunks[:3]:
        print(f"Chunk {chunk['chunk_index']}: {len(chunk['tables'])} tables")
        print(f"Text: {chunk['text'][:100]}...")


def example_table(pdf_path: str):
    """Example of table chunking."""
    from chunking_strategies.table_chunking import table_chunker

    print("\n=== Table Chunking Example ===")

    chunks = table_chunker(
        pdf_path,
        include_context=True,
        table_format="markdown"
    )

    print(f"Found {len(chunks)} tables")
    for chunk in chunks[:3]:
        print(f"\nTable on page {chunk['page']}")
        print(f"Size: {chunk['num_rows']} × {chunk['num_cols']}")
        print(f"Table:\n{chunk['table_data'][:200]}...")


def example_code(pdf_path: str):
    """Example of code chunking."""
    from chunking_strategies.code_chunking import code_chunker

    print("\n=== Code Chunking Example ===")

    reader = PdfReader(pdf_path)
    text = "".join(page.extract_text() for page in reader.pages)

    chunks = code_chunker(
        text,
        method="ast",
        language="python",
        detect_code_blocks=True
    )

    print(f"Found {len(chunks)} code chunks")
    for chunk in chunks[:5]:
        if chunk['type'] == 'function':
            print(f"\nFunction: {chunk['name']}")
            print(f"Code: {chunk['code'][:100]}...")
        elif chunk['type'] == 'class':
            print(f"\nClass: {chunk['name']}")
            print(f"Methods: {chunk['methods']}")


def example_combined(pdf_path: str):
    """Example of combining multiple strategies."""
    from chunking_strategies import (
        table_chunker,
        code_chunker,
        recursive_chunker
    )

    print("\n=== Combined Strategy Example ===")

    reader = PdfReader(pdf_path)
    text = "".join(page.extract_text() for page in reader.pages)

    # Extract different content types
    tables = table_chunker(pdf_path, include_context=True)
    code = code_chunker(text, detect_code_blocks=True, language="python")
    text_chunks = recursive_chunker(text, chunk_size=1000)

    print(f"Extracted:")
    print(f"  - {len(tables)} tables")
    print(f"  - {len(code)} code blocks")
    print(f"  - {len(text_chunks)} text chunks")

    # Organize by type
    all_chunks = {
        "tables": tables,
        "code": code,
        "text": text_chunks
    }

    return all_chunks


if __name__ == "__main__":
    # Replace with your PDF path
    pdf_path = "sample.pdf"

    if not Path(pdf_path).exists():
        print(f"Please provide a valid PDF path. '{pdf_path}' not found.")
        print("\nUsage:")
        print("  pdf_path = 'your_document.pdf'")
        print("  example_recursive(pdf_path)")
    else:
        # Run examples (comment out strategies you don't have dependencies for)
        try:
            example_fixed_size(pdf_path)
        except ImportError as e:
            print(f"Skipping fixed_size: {e}")

        try:
            example_recursive(pdf_path)
        except ImportError as e:
            print(f"Skipping recursive: {e}")

        try:
            example_semantic(pdf_path)
        except ImportError as e:
            print(f"Skipping semantic (requires sentence-transformers): {e}")

        try:
            example_document_based(pdf_path)
        except ImportError as e:
            print(f"Skipping document_based: {e}")

        try:
            example_docling(pdf_path)
        except ImportError as e:
            print(f"Skipping docling (requires docling): {e}")

        try:
            example_table(pdf_path)
        except ImportError as e:
            print(f"Skipping table (requires pdfplumber): {e}")

        try:
            example_code(pdf_path)
        except ImportError as e:
            print(f"Skipping code: {e}")

        print("\n=== All examples completed ===")
