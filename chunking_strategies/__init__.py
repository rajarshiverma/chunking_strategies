"""
Chunking Strategies Package

A comprehensive collection of text chunking strategies for processing
PDF documents extracted with PyPDF.

Available strategies:
- fixed_size: Fixed-size chunking by characters or tokens
- recursive: Hierarchical chunking respecting text boundaries
- semantic: Similarity-based semantic chunking
- document_based: Document structure-aware chunking
- docling: Advanced document parsing with Docling
- table_chunking: Table-specific extraction and chunking
- code_chunking: Code-aware chunking with AST parsing
"""

__version__ = "0.1.0"

# Import main chunking functions
from .fixed_size import fixed_size_chunker
from .recursive import recursive_chunker
from .semantic import semantic_chunker
from .document_based import document_chunker
from .docling import docling_chunker
from .table_chunking import table_chunker
from .code_chunking import code_chunker

__all__ = [
    "fixed_size_chunker",
    "recursive_chunker",
    "semantic_chunker",
    "document_chunker",
    "docling_chunker",
    "table_chunker",
    "code_chunker",
]
