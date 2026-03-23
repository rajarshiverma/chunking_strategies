# 📚 Chunking Strategies for PDF Documents

8 different text chunking strategies with **copy-paste ready functions**. Choose the right strategy for your use case!

## 🚀 Quick Start

### Copy-Paste Approach (Recommended)
```python
# 1. Copy function from any strategy's standalone.py file
# 2. Use it directly - no installation needed!

from pypdf import PdfReader

reader = PdfReader("document.pdf")
text = "".join(page.extract_text() for page in reader.pages)

# Copy chunk_by_characters from fixed_size/standalone.py
chunks = chunk_by_characters(text, chunk_size=1000, overlap=200)
print(f"Created {len(chunks)} chunks")
```

**→ See [STANDALONE_GUIDE.md](STANDALONE_GUIDE.md) for complete instructions**

## 📊 See It In Action

**[QUICK_COMPARISON.md](QUICK_COMPARISON.md)** shows side-by-side examples:
- Same input text
- All 8 strategies applied
- Actual output shown
- Choose by seeing results!

## 🎯 The 8 Strategies

| # | Strategy | What It Does | Best For | Copy-Paste |
|---|----------|--------------|----------|------------|
| 1 | **Fixed-Size** | Fixed char/token count | Token limits | [✅](chunking_strategies/fixed_size/standalone.py) |
| 2 | **Recursive** ⭐ | Respects boundaries | **Default choice** | [✅](chunking_strategies/recursive/standalone.py) |
| 3 | **Semantic** | Groups by meaning | Topic coherence | [✅](chunking_strategies/semantic/standalone.py) |
| 4 | **Document-Based** | Split by pages/sections | Structured docs | ❌ |
| 5 | **Metadata-Rich** 🆕 | Tracks pages/headings | Citations/refs | [✅](chunking_strategies/metadata_rich/standalone.py) |
| 6 | **Table** | Extracts tables | Data extraction | [✅](chunking_strategies/table_chunking/standalone.py) |
| 7 | **Code** | Parses code blocks | Technical docs | [✅](chunking_strategies/code_chunking/standalone.py) |
| 8 | **Docling** | Advanced parsing | Complex PDFs | ❌ |

## 🎨 Example Outputs

### Fixed-Size (100 chars)
```
Input: "Machine learning is..."
Output:
  Chunk 1: "Machine learning is a subset of artificial intelligence. It enables systems to learn from data wi"
  Chunk 2: "thout explicit programming. Deep learning uses neural networks..."
```

### Recursive (respects sentences)
```
Input: "Machine learning is..."
Output:
  Chunk 1: "Machine learning is a subset of artificial intelligence."
  Chunk 2: "It enables systems to learn from data without explicit programming."
```

### Semantic (groups by topic)
```
Input: "ML is great. AI is useful. Dogs are pets. Cats are animals."
Output:
  Chunk 1: "ML is great. AI is useful." (AI topic)
  Chunk 2: "Dogs are pets. Cats are animals." (Animals topic)
```

**→ See [QUICK_COMPARISON.md](QUICK_COMPARISON.md) for all strategies!**

## 📁 What's Inside

```
chunking_strategies/
├── 📄 README.md (this file)
├── 📄 QUICK_COMPARISON.md        ← See all strategies compared
├── 📄 STANDALONE_GUIDE.md        ← Copy-paste instructions
├── 📄 PROJECT_SUMMARY.md         ← Complete overview
│
├── fixed_size/                   ← Strategy 1
│   ├── standalone.py             ← Copy from here!
│   ├── README.md                 ← See examples
│   ├── chunker.py, test_chunker.py, requirements.txt
│
├── recursive/                    ← Strategy 2 (Best default)
│   ├── standalone.py             ← Copy from here!
│   ├── README.md                 ← See examples
│
├── semantic/                     ← Strategy 3
│   ├── standalone.py             ← Copy from here!
│   ├── README.md                 ← See examples
│
├── metadata_rich/                ← Strategy 5 (NEW!)
│   ├── standalone.py             ← Copy from here!
│   ├── README.md                 ← See examples
│
├── table_chunking/               ← Strategy 6
│   ├── standalone.py             ← Copy from here!
│   ├── README.md                 ← See examples
│
├── code_chunking/                ← Strategy 7
│   ├── standalone.py             ← Copy from here!
│   ├── README.md                 ← See examples
│
└── [document_based, docling folders...]
```

## 🎯 How to Choose?

```
┌─────────────────────────────────────┐
│  Choose Your Strategy               │
└─────────────────────────────────────┘

Need citations/page numbers?
  └─→ Metadata-Rich

Has lots of tables?
  └─→ Table Chunking

Has code examples?
  └─→ Code Chunking

Multiple distinct topics?
  └─→ Semantic

Has clear sections/headers?
  └─→ Document-Based

Need exact token count?
  └─→ Fixed-Size

Not sure? Start here ✨
  └─→ Recursive (Best Default)
```

## 💡 Usage Examples

### Example 1: Basic Chunking
```python
from pypdf import PdfReader

# Copy recursive_text_splitter from recursive/standalone.py
reader = PdfReader("document.pdf")
text = "".join(page.extract_text() for page in reader.pages)

chunks = recursive_text_splitter(text, chunk_size=1000, overlap=200)
print(f"Created {len(chunks)} chunks")
```

### Example 2: Extract Tables
```python
# Copy extract_tables_from_pdf from table_chunking/standalone.py
tables = extract_tables_from_pdf("report.pdf", table_format="markdown")

for table in tables:
    print(f"Table on page {table['page']}: {table['num_rows']} rows")
    print(table['table_data'])
```

### Example 3: With Metadata
```python
# Copy chunk_with_page_metadata from metadata_rich/standalone.py
chunks = chunk_with_page_metadata("paper.pdf", chunk_size=1000)

for chunk in chunks:
    print(f"Pages {chunk['page_start']}-{chunk['page_end']}")
    print(f"Heading: {chunk['heading']}")
    print(f"Text: {chunk['text'][:100]}...")
```

### Example 4: Combine Strategies
```python
# Extract different content types separately
tables = extract_tables_from_pdf("report.pdf")
code_blocks = chunk_python_code_by_ast(text)
text_chunks = recursive_text_splitter(text)

print(f"Extracted: {len(tables)} tables, {len(code_blocks)} code blocks")
```

## 📚 Documentation

### Main Guides
- **[QUICK_COMPARISON.md](QUICK_COMPARISON.md)** - See all strategies with actual output
- **[STANDALONE_GUIDE.md](STANDALONE_GUIDE.md)** - Copy-paste instructions
- **[PROJECT_SUMMARY.md](PROJECT_SUMMARY.md)** - Complete project overview

### Strategy Details (with examples!)
- [Fixed-Size](chunking_strategies/fixed_size/README.md)
- [Recursive](chunking_strategies/recursive/README.md)
- [Semantic](chunking_strategies/semantic/README.md)
- [Document-Based](chunking_strategies/document_based/README.md)
- [Metadata-Rich](chunking_strategies/metadata_rich/README.md) 🆕
- [Table](chunking_strategies/table_chunking/README.md)
- [Code](chunking_strategies/code_chunking/README.md)
- [Docling](chunking_strategies/docling/README.md)

## ⚙️ Installation

### For Copy-Paste Approach
```bash
pip install pypdf  # Core dependency

# Optional: Install only what you need
pip install tiktoken              # For fixed-size token chunking
pip install sentence-transformers # For semantic chunking
pip install pdfplumber           # For table extraction
pip install docling              # For advanced parsing
```

### For Package Approach
```bash
pip install pypdf
# Then import from chunking_strategies
```

## ✨ What Makes This Special

✅ **8 different strategies** for different use cases
✅ **Copy-paste ready** - no package installation needed
✅ **Real examples** - every README shows actual input/output
✅ **Well documented** - multiple guides for different needs
✅ **Production ready** - with tests, error handling, type hints
✅ **Flexible** - use as package or copy individual functions

## 🏁 Get Started Now

1. **Read** [QUICK_COMPARISON.md](QUICK_COMPARISON.md) to see examples
2. **Choose** a strategy that fits your needs
3. **Copy** functions from `standalone.py` files
4. **Use** in your project!

**No complex setup - just copy and run!** 🚀

---

**Questions?** Check [PROJECT_SUMMARY.md](PROJECT_SUMMARY.md) for complete overview.
