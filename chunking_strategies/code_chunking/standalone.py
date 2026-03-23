"""
Standalone Code Chunking Functions

Copy-paste these functions directly into your project!
Only requires: pypdf (and Python's built-in ast module)
"""

from typing import List, Dict, Any
import ast
import re


def extract_code_blocks(text: str) -> List[Dict[str, Any]]:
    """
    Detect code blocks in text (markdown or indented).

    Args:
        text: Text that may contain code blocks

    Returns:
        List of detected code blocks

    Example:
        >>> blocks = extract_code_blocks(document_text)
        >>> for block in blocks:
        ...     print(f"{block['language']}: {block['code'][:50]}...")
    """
    code_blocks = []

    # Markdown code blocks
    markdown_pattern = r'```(\w+)?\n(.*?)```'
    for match in re.finditer(markdown_pattern, text, re.DOTALL):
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

    return code_blocks


def chunk_python_code_by_ast(code: str) -> List[Dict[str, Any]]:
    """
    Chunk Python code using AST (Abstract Syntax Tree).

    Args:
        code: Python source code

    Returns:
        List of code chunks (functions, classes, etc.)

    Example:
        >>> chunks = chunk_python_code_by_ast(python_code)
        >>> functions = [c for c in chunks if c['type'] == 'function']
    """
    chunks = []

    try:
        tree = ast.parse(code)
    except SyntaxError:
        return [{"type": "unparseable", "code": code, "error": "Syntax error"}]

    # Extract imports
    imports = []
    for node in ast.walk(tree):
        if isinstance(node, (ast.Import, ast.ImportFrom)):
            imports.append(ast.get_source_segment(code, node))

    # Extract functions and classes
    for node in tree.body:
        if isinstance(node, ast.FunctionDef):
            chunks.append({
                "type": "function",
                "name": node.name,
                "code": ast.get_source_segment(code, node),
                "line_start": node.lineno,
                "line_end": node.end_lineno,
                "is_async": isinstance(node, ast.AsyncFunctionDef),
                "imports": imports
            })

        elif isinstance(node, ast.ClassDef):
            methods = [item.name for item in node.body if isinstance(item, ast.FunctionDef)]
            chunks.append({
                "type": "class",
                "name": node.name,
                "code": ast.get_source_segment(code, node),
                "line_start": node.lineno,
                "line_end": node.end_lineno,
                "methods": methods,
                "imports": imports
            })

    return chunks


def chunk_code_by_functions(code: str, language: str = "python") -> List[Dict[str, Any]]:
    """
    Chunk code by detecting functions using regex (works for multiple languages).

    Args:
        code: Source code
        language: Programming language

    Returns:
        List of code chunks

    Example:
        >>> chunks = chunk_code_by_functions(javascript_code, language="javascript")
    """
    patterns = {
        "python": r'^(def|class|async def)\s+(\w+)',
        "javascript": r'^(function|class|const|let|var)\s+(\w+)',
        "java": r'^(public|private|protected)?\s*(static)?\s*\w+\s+(\w+)\s*\(',
    }

    pattern = patterns.get(language.lower(), r'^(def|function|class)\s+(\w+)')

    lines = code.split('\n')
    chunks = []
    current_chunk = []
    current_name = None

    for line in lines:
        match = re.match(pattern, line.strip())

        if match and current_chunk:
            # Save previous chunk
            chunks.append({
                "type": "code_block",
                "name": current_name or f"block_{len(chunks)}",
                "code": '\n'.join(current_chunk),
                "language": language,
                "lines": len(current_chunk)
            })
            current_chunk = [line]
            current_name = match.group(2) if match.lastindex >= 2 else None
        else:
            current_chunk.append(line)

    if current_chunk:
        chunks.append({
            "type": "code_block",
            "name": current_name or f"block_{len(chunks)}",
            "code": '\n'.join(current_chunk),
            "language": language,
            "lines": len(current_chunk)
        })

    return chunks


# Example usage:
if __name__ == "__main__":
    # Example 1: Extract code blocks from text
    text = """
Here's a Python example:

```python
def hello(name):
    return f"Hello, {name}"

class Greeter:
    def greet(self):
        print("Hi!")
```
"""

    blocks = extract_code_blocks(text)
    print(f"Found {len(blocks)} code blocks")

    # Example 2: Chunk Python code
    if blocks and blocks[0]['language'] == 'python':
        chunks = chunk_python_code_by_ast(blocks[0]['code'])
        print(f"\nParsed {len(chunks)} code elements:")
        for chunk in chunks:
            print(f"  - {chunk['type']}: {chunk.get('name', 'N/A')}")
