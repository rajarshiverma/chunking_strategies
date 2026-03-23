"""
Code-specific chunking functions.

This module provides functions to chunk code extracted from PDFs,
preserving code structure and syntax.
"""

from typing import List, Dict, Any, Optional
import re
import ast


def detect_code_blocks(text: str) -> List[Dict[str, Any]]:
    """
    Detect code blocks in text.

    Args:
        text: Input text that may contain code blocks

    Returns:
        List of detected code blocks with metadata
    """
    code_blocks = []

    # Pattern for markdown code blocks
    markdown_pattern = r'```(\w+)?\n(.*?)```'
    matches = re.finditer(markdown_pattern, text, re.DOTALL)

    for match in matches:
        language = match.group(1) or "unknown"
        code = match.group(2)

        code_blocks.append({
            "type": "markdown_code_block",
            "language": language,
            "code": code,
            "start": match.start(),
            "end": match.end(),
            "lines": len(code.split('\n'))
        })

    # Pattern for indented code blocks (4+ spaces)
    lines = text.split('\n')
    current_block = []
    block_start = 0

    for i, line in enumerate(lines):
        if line.startswith('    ') and line.strip():
            if not current_block:
                block_start = text.find(line)
            current_block.append(line)
        else:
            if len(current_block) >= 3:  # At least 3 lines
                code = '\n'.join(current_block)
                code_blocks.append({
                    "type": "indented_code_block",
                    "language": "unknown",
                    "code": code,
                    "start": block_start,
                    "end": block_start + len(code),
                    "lines": len(current_block)
                })
            current_block = []

    return code_blocks


def chunk_by_ast(
    code: str,
    language: str = "python",
    include_imports: bool = True
) -> List[Dict[str, Any]]:
    """
    Chunk code by parsing its AST (Abstract Syntax Tree).

    Args:
        code: Source code string
        language: Programming language (currently supports "python")
        include_imports: Include import statements in chunks

    Returns:
        List of code chunks with metadata
    """
    if language.lower() != "python":
        # For non-Python, fall back to simple chunking
        return chunk_by_functions(code, language)

    chunks = []

    try:
        tree = ast.parse(code)
    except SyntaxError:
        # If parsing fails, return whole code as one chunk
        return [{
            "type": "unparseable",
            "code": code,
            "language": language,
            "error": "Syntax error in code"
        }]

    # Extract imports
    imports = []
    for node in ast.walk(tree):
        if isinstance(node, (ast.Import, ast.ImportFrom)):
            imports.append(ast.get_source_segment(code, node))

    # Extract top-level elements
    for node in tree.body:
        chunk_data = _extract_ast_node(node, code, language)

        if chunk_data:
            if include_imports and imports and chunk_data["type"] in ["function", "class"]:
                chunk_data["imports"] = imports

            chunks.append(chunk_data)

    return chunks


def _extract_ast_node(node: ast.AST, code: str, language: str) -> Optional[Dict[str, Any]]:
    """Extract information from an AST node."""
    if isinstance(node, ast.FunctionDef):
        return {
            "type": "function",
            "name": node.name,
            "code": ast.get_source_segment(code, node),
            "language": language,
            "line_start": node.lineno,
            "line_end": node.end_lineno,
            "is_async": isinstance(node, ast.AsyncFunctionDef),
            "decorators": [ast.get_source_segment(code, d) for d in node.decorator_list]
        }

    elif isinstance(node, ast.ClassDef):
        methods = []
        for item in node.body:
            if isinstance(item, ast.FunctionDef):
                methods.append(item.name)

        return {
            "type": "class",
            "name": node.name,
            "code": ast.get_source_segment(code, node),
            "language": language,
            "line_start": node.lineno,
            "line_end": node.end_lineno,
            "methods": methods,
            "decorators": [ast.get_source_segment(code, d) for d in node.decorator_list]
        }

    elif isinstance(node, (ast.Import, ast.ImportFrom)):
        return {
            "type": "import",
            "code": ast.get_source_segment(code, node),
            "language": language,
            "line_start": node.lineno
        }

    return None


def chunk_by_functions(
    code: str,
    language: str = "python",
    max_chunk_size: int = 1000
) -> List[Dict[str, Any]]:
    """
    Chunk code by detecting function/method definitions using regex.

    Args:
        code: Source code string
        language: Programming language
        max_chunk_size: Maximum size of each chunk

    Returns:
        List of code chunks
    """
    chunks = []

    # Language-specific function patterns
    patterns = {
        "python": r'^(def|class|async def)\s+(\w+)',
        "javascript": r'^(function|class|const|let|var)\s+(\w+)',
        "java": r'^(public|private|protected)?\s*(static)?\s*\w+\s+(\w+)\s*\(',
        "c": r'^\w+\s+(\w+)\s*\(',
        "cpp": r'^\w+\s+(\w+)\s*\(',
    }

    pattern = patterns.get(language.lower(), r'^(def|function|class)\s+(\w+)')

    lines = code.split('\n')
    current_chunk = []
    current_name = None
    current_type = None

    for i, line in enumerate(lines):
        match = re.match(pattern, line.strip())

        if match and current_chunk:
            # Save previous chunk
            chunk_code = '\n'.join(current_chunk)
            chunks.append({
                "type": current_type or "code_block",
                "name": current_name or f"block_{len(chunks)}",
                "code": chunk_code,
                "language": language,
                "line_start": i - len(current_chunk) + 1,
                "line_end": i,
                "lines": len(current_chunk)
            })

            current_chunk = [line]
            current_name = match.group(2) if match.lastindex >= 2 else match.group(1)
            current_type = "function" if "def" in match.group(0) or "function" in match.group(0) else "class"

        else:
            current_chunk.append(line)

            # Split if chunk gets too large
            if len('\n'.join(current_chunk)) > max_chunk_size and current_chunk:
                chunk_code = '\n'.join(current_chunk)
                chunks.append({
                    "type": current_type or "code_block",
                    "name": current_name or f"block_{len(chunks)}",
                    "code": chunk_code,
                    "language": language,
                    "lines": len(current_chunk)
                })
                current_chunk = []
                current_name = None
                current_type = None

    # Add remaining chunk
    if current_chunk:
        chunk_code = '\n'.join(current_chunk)
        chunks.append({
            "type": current_type or "code_block",
            "name": current_name or f"block_{len(chunks)}",
            "code": chunk_code,
            "language": language,
            "lines": len(current_chunk)
        })

    return chunks


def code_chunker(
    data: str,
    method: str = "ast",
    language: str = "python",
    detect_code_blocks: bool = True,
    include_imports: bool = True,
    max_chunk_size: int = 1000
) -> List[Dict[str, Any]]:
    """
    Main entry point for code-specific chunking.

    Args:
        data: Text or code string (from PyPDF extraction)
        method: Chunking method - "ast" or "functions"
        language: Programming language
        detect_code_blocks: Detect code blocks in text
        include_imports: Include import statements
        max_chunk_size: Maximum chunk size for function-based chunking

    Returns:
        List of code chunks with metadata

    Example:
        # Chunk Python code from PDF
        >>> from pypdf import PdfReader
        >>> reader = PdfReader("python_tutorial.pdf")
        >>> text = "".join(page.extract_text() for page in reader.pages)
        >>> chunks = code_chunker(
        ...     text,
        ...     method="ast",
        ...     language="python",
        ...     detect_code_blocks=True
        ... )

        # Process chunks
        >>> for chunk in chunks:
        ...     if chunk['type'] == 'function':
        ...         print(f"Function: {chunk['name']}")
        ...         print(chunk['code'])
    """
    # First, try to detect code blocks if requested
    if detect_code_blocks:
        code_blocks = detect_code_blocks(data)

        if code_blocks:
            all_chunks = []

            for block in code_blocks:
                # Chunk each code block
                if method == "ast" and block["language"] == "python":
                    chunks = chunk_by_ast(
                        block["code"],
                        language=block["language"],
                        include_imports=include_imports
                    )
                else:
                    chunks = chunk_by_functions(
                        block["code"],
                        language=block.get("language", language),
                        max_chunk_size=max_chunk_size
                    )

                # Add block metadata
                for chunk in chunks:
                    chunk["source_block"] = {
                        "type": block["type"],
                        "start": block["start"],
                        "end": block["end"]
                    }

                all_chunks.extend(chunks)

            if all_chunks:
                return all_chunks

    # If no code blocks detected or detect_code_blocks=False, treat whole data as code
    if method == "ast" and language == "python":
        return chunk_by_ast(data, language, include_imports)
    else:
        return chunk_by_functions(data, language, max_chunk_size)
