# Chunking Strategies

Multiple text chunking strategies for PDF documents. **Copy-paste ready functions** - no package installation required!

## 🎯 Two Ways to Use

### Option 1: Copy-Paste Standalone Functions (Recommended)
Each strategy has a `standalone.py` file with ready-to-copy functions.

```python
# 1. Copy function from fixed_size/standalone.py
# 2. Paste into your project
# 3. Use it!

from pypdf import PdfReader

reader = PdfReader("document.pdf")
text = "".join(page.extract_text() for page in reader.pages)

chunks = chunk_by_characters(text, chunk_size=1000, overlap=200)
```

See **[STANDALONE_GUIDE.md](../STANDALONE_GUIDE.md)** for copy-paste instructions.

### Option 2: Use as Package
```bash
pip install pypdf  # + strategy-specific dependencies
```

```python
from pypdf import PdfReader
from chunking_strategies import recursive_chunker

reader = PdfReader("document.pdf")
text = "".join(page.extract_text() for page in reader.pages)

chunks = recursive_chunker(text, chunk_size=1000, overlap=200)
```

## 📚 8 Chunking Strategies

### 1. **Fixed-Size** - Fixed character/token count
```python
chunks = chunk_by_characters(text, chunk_size=1000, overlap=200)
```
✅ Embedding models, token limits | [Details](fixed_size/README.md) | [Copy-paste](fixed_size/standalone.py)

### 2. **Recursive** - Respects paragraphs/sentences (Best Default)
```python
chunks = recursive_text_splitter(text, chunk_size=1000, overlap=200)
```
✅ General documents, readable boundaries | [Details](recursive/README.md) | [Copy-paste](recursive/standalone.py)

### 3. **Semantic** - Groups by meaning/similarity
```python
chunks = semantic_chunker(text, similarity_threshold=0.5)
```
✅ Topic coherence, QA systems | [Details](semantic/README.md) | [Copy-paste](semantic/standalone.py)

### 4. **Document-Based** - Split by pages/sections/headers
```python
chunks = document_chunker("doc.pdf", method="pages", pages_per_chunk=2)
```
✅ Structured documents, academic papers | [Details](document_based/README.md)

### 5. **Metadata-Rich** - Preserves page numbers, sections, headings
```python
chunks = metadata_rich_chunker("doc.pdf", chunk_size=1000)
```
✅ Citations, navigation, references | [Details](metadata_rich/README.md) | [Copy-paste](metadata_rich/standalone.py)

### 6. **Table Chunking** - Extracts tables with structure
```python
chunks = extract_tables_from_pdf("report.pdf", table_format="markdown")
```
✅ Financial reports, data extraction | [Details](table_chunking/README.md) | [Copy-paste](table_chunking/standalone.py)

### 7. **Code Chunking** - Parse code blocks (Python/JS/Java/C++)
```python
chunks = chunk_python_code_by_ast(code)
```
✅ Technical docs, programming tutorials | [Details](code_chunking/README.md) | [Copy-paste](code_chunking/standalone.py)

### 8. **Docling** - Advanced parsing with better table handling
```python
chunks = docling_chunker("doc.pdf", extract_tables=True)
```
✅ Complex PDFs, better than PyPDF | [Details](docling/README.md)

## 📊 Quick Comparison

| Strategy | Speed | Best For | Standalone |
|----------|-------|----------|------------|
| Fixed-Size | ⚡⚡⚡ | Token limits | [✅](fixed_size/standalone.py) |
| **Recursive** | ⚡⚡⚡ | **Default choice** | [✅](recursive/standalone.py) |
| Semantic | ⚡ | Topic grouping | [✅](semantic/standalone.py) |
| Document | ⚡⚡ | Structured docs | ❌ |
| Metadata-Rich | ⚡⚡ | Citations/refs | [✅](metadata_rich/standalone.py) |
| Table | ⚡⚡ | Data extraction | [✅](table_chunking/standalone.py) |
| Code | ⚡⚡⚡ | Technical docs | [✅](code_chunking/standalone.py) |
| Docling | ⚡ | Complex tables | ❌ |

**See [QUICK_COMPARISON.md](../QUICK_COMPARISON.md) for side-by-side examples with actual output!**

## 🎯 How to Choose?

```
Need citations/page numbers? → Metadata-Rich
Has tables? → Table Chunking
Has code? → Code Chunking
Multiple topics? → Semantic
Has clear sections? → Document-Based
Token limits? → Fixed-Size
Not sure? → Recursive (best default)
```

**Full decision tree: [QUICK_COMPARISON.md](../QUICK_COMPARISON.md)**

## 📖 Documentation

Each strategy has its own README with **sample input/output**:
- [Fixed-Size](fixed_size/README.md) - See chunking by characters/tokens
- [Recursive](recursive/README.md) - See paragraph-aware chunking
- [Semantic](semantic/README.md) - See topic-based grouping
- [Document-Based](document_based/README.md) - See page/section splits
- [Metadata-Rich](metadata_rich/README.md) - See metadata preservation
- [Table](table_chunking/README.md) - See table extraction examples
- [Code](code_chunking/README.md) - See code parsing output
- [Docling](docling/README.md) - See improved table handling

## 🔧 Copy-Paste Guide

**[STANDALONE_GUIDE.md](../STANDALONE_GUIDE.md)** - Complete instructions for using standalone functions

## 🧪 Testing

Each strategy includes unit tests:

```bash
# Run tests for a specific strategy
cd fixed_size
pytest test_chunker.py -v

# Run all tests
pytest chunking_strategies/ -v

# Run only fast tests (skip slow model-loading tests)
pytest -m "not slow"
```

## 📦 Package Structure

```
chunking_strategies/
├── __init__.py
├── README.md
├── requirements.txt
├── fixed_size/
│   ├── __init__.py
│   ├── chunker.py
│   ├── README.md
│   ├── requirements.txt
│   └── test_chunker.py
├── recursive/
│   ├── __init__.py
│   ├── chunker.py
│   ├── README.md
│   ├── requirements.txt
│   └── test_chunker.py
├── semantic/
│   ├── __init__.py
│   ├── chunker.py
│   ├── README.md
│   ├── requirements.txt
│   └── test_chunker.py
├── document_based/
│   ├── __init__.py
│   ├── chunker.py
│   ├── README.md
│   ├── requirements.txt
│   └── test_chunker.py
├── docling/
│   ├── __init__.py
│   ├── chunker.py
│   ├── README.md
│   ├── requirements.txt
│   └── test_chunker.py
├── table_chunking/
│   ├── __init__.py
│   ├── chunker.py
│   ├── README.md
│   ├── requirements.txt
│   └── test_chunker.py
└── code_chunking/
    ├── __init__.py
    ├── chunker.py
    ├── README.md
    ├── requirements.txt
    └── test_chunker.py
```

## 🛠️ Dependencies

Core dependencies:
- `pypdf`: PDF reading and text extraction

Strategy-specific dependencies:
- **Fixed-Size**: `tiktoken` (for token-based chunking)
- **Semantic**: `sentence-transformers`, `scikit-learn`, `nltk`
- **Docling**: `docling`, `pandas`
- **Table**: `pdfplumber`
- **Code**: Built-in `ast` module (no extra deps)

## 💡 Example: Combining Strategies

```python
from pypdf import PdfReader

reader = PdfReader("technical_report.pdf")
text = "".join(page.extract_text() for page in reader.pages)

# Extract different content types
tables = extract_tables_from_pdf("technical_report.pdf")
code = chunk_python_code_by_ast(text)
text_chunks = recursive_text_splitter(text, chunk_size=1000)

print(f"Extracted: {len(tables)} tables, {len(code)} code blocks, {len(text_chunks)} text chunks")
```

## 🚀 Getting Started

1. **Read**: [QUICK_COMPARISON.md](../QUICK_COMPARISON.md) to see examples
2. **Choose**: Pick a strategy based on your needs
3. **Copy**: Get functions from `standalone.py` files
4. **Use**: Paste into your project and run!

**No package installation needed** - just copy the functions you need!

## 📝 License

This project is provided as-is for educational and commercial use.

## 🤝 Contributing

Each strategy is self-contained, making it easy to add new strategies or improve existing ones. Feel free to extend this package with your own chunking strategies!
