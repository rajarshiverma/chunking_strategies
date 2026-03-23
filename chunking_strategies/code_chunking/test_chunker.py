"""Tests for code-specific chunking module."""

import pytest
from chunker import (
    detect_code_blocks,
    chunk_by_ast,
    chunk_by_functions,
    code_chunker
)


def test_detect_code_blocks_markdown():
    """Test detection of markdown code blocks."""
    text = """
Some text here.

```python
def hello():
    print("Hello")
```

More text.
"""

    blocks = detect_code_blocks(text)

    assert len(blocks) > 0
    assert blocks[0]["language"] == "python"
    assert "def hello" in blocks[0]["code"]


def test_detect_code_blocks_indented():
    """Test detection of indented code blocks."""
    text = """
Some text.

    def function1():
        return 1

    def function2():
        return 2

More text.
"""

    blocks = detect_code_blocks(text)

    assert len(blocks) > 0
    assert "def function1" in blocks[0]["code"]


def test_chunk_by_ast_function():
    """Test AST chunking of functions."""
    code = """
import os

def greet(name):
    return f"Hello, {name}"

def farewell(name):
    return f"Goodbye, {name}"
"""

    chunks = chunk_by_ast(code, language="python")

    functions = [c for c in chunks if c["type"] == "function"]
    assert len(functions) == 2
    assert functions[0]["name"] == "greet"
    assert functions[1]["name"] == "farewell"


def test_chunk_by_ast_class():
    """Test AST chunking of classes."""
    code = """
class MyClass:
    def __init__(self):
        pass

    def method1(self):
        pass

    def method2(self):
        pass
"""

    chunks = chunk_by_ast(code, language="python")

    classes = [c for c in chunks if c["type"] == "class"]
    assert len(classes) == 1
    assert classes[0]["name"] == "MyClass"
    assert "method1" in classes[0]["methods"]
    assert "method2" in classes[0]["methods"]


def test_chunk_by_ast_with_decorators():
    """Test AST chunking with decorators."""
    code = """
@staticmethod
def static_func():
    pass

@property
def prop_func(self):
    return self._value
"""

    chunks = chunk_by_ast(code, language="python")

    functions = [c for c in chunks if c["type"] == "function"]
    assert len(functions) == 2
    assert any("@staticmethod" in str(c.get("decorators", [])) for c in functions)


def test_chunk_by_ast_syntax_error():
    """Test AST chunking with invalid syntax."""
    code = "def bad_syntax(:"

    chunks = chunk_by_ast(code, language="python")

    assert len(chunks) == 1
    assert chunks[0]["type"] == "unparseable"


def test_chunk_by_functions_python():
    """Test function-based chunking for Python."""
    code = """
def func1():
    pass

def func2():
    pass

class MyClass:
    pass
"""

    chunks = chunk_by_functions(code, language="python")

    assert len(chunks) > 0
    names = [c["name"] for c in chunks]
    assert "func1" in names
    assert "func2" in names


def test_chunk_by_functions_javascript():
    """Test function-based chunking for JavaScript."""
    code = """
function hello() {
    console.log("Hello");
}

const greet = () => {
    console.log("Greet");
}
"""

    chunks = chunk_by_functions(code, language="javascript")

    assert len(chunks) > 0


def test_code_chunker_with_detection():
    """Test main code chunker with block detection."""
    text = """
Here's some code:

```python
def example():
    return 42
```

And more text.
"""

    chunks = code_chunker(
        text,
        method="ast",
        language="python",
        detect_code_blocks=True
    )

    assert len(chunks) > 0


def test_code_chunker_without_detection():
    """Test code chunker treating all input as code."""
    code = """
def func1():
    pass

def func2():
    pass
"""

    chunks = code_chunker(
        code,
        method="ast",
        language="python",
        detect_code_blocks=False
    )

    functions = [c for c in chunks if c["type"] == "function"]
    assert len(functions) == 2


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
