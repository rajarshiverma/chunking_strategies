# Document-Based Chunking

Split by document structure: pages, sections, headers.

## 📊 Sample Data

```
PDF with 3 pages:

Page 1:
"# Introduction
This research explores machine learning applications.

## Background
Previous work has shown..."

Page 2:
"# Methods
## Data Collection
We gathered 10,000 samples.

## Analysis
Statistical methods were applied..."

Page 3:
"# Results
The model achieved 95% accuracy.

# Conclusion
Our findings suggest..."
```

## 🔄 How It Chunks

### Method 1: By Pages

```python
chunks = document_chunker("doc.pdf", method="pages", pages_per_chunk=1)
```

**Output:**
```
Chunk 1:
{
  "text": "# Introduction\nThis research explores...",
  "page_range": (1, 1),
  "total_pages": 3
}

Chunk 2:
{
  "text": "# Methods\n## Data Collection...",
  "page_range": (2, 2),
  "total_pages": 3
}

Chunk 3:
{
  "text": "# Results\nThe model achieved...",
  "page_range": (3, 3),
  "total_pages": 3
}
```

### Method 2: By Structure (Headings)

```python
chunks = document_chunker(text, method="structure", max_chunk_size=500)
```

**Output:**
```
Chunk 1:
{
  "text": "# Introduction\nThis research explores machine learning applications.",
  "section": "Introduction",
  "size": 68
}

Chunk 2:
{
  "text": "## Background\nPrevious work has shown...",
  "section": "Background",
  "size": 120
}

Chunk 3:
{
  "text": "# Methods\n## Data Collection\nWe gathered 10,000 samples.",
  "section": "Methods",
  "size": 85
}

Chunk 4:
{
  "text": "# Results\nThe model achieved 95% accuracy.",
  "section": "Results",
  "size": 52
}
```

## 💡 Quick Usage

```python
from pypdf import PdfReader

# By pages
chunks = document_chunker("document.pdf", method="pages", pages_per_chunk=2)

# By structure
reader = PdfReader("document.pdf")
text = "".join(page.extract_text() for page in reader.pages)
chunks = document_chunker(text, method="structure", max_chunk_size=2000)

# Access metadata
for chunk in chunks:
    print(f"Section: {chunk['section']}")
    print(f"Text: {chunk['text'][:100]}...")
```

## 🎯 Detected Headers

Automatically detects:
- Markdown: `# Header`, `## Subheader`
- Numbered: `1. Section`, `1.1 Subsection`
- ALL CAPS: `INTRODUCTION`
- Chapters: `Chapter 1: Title`

## ✅ Best For
- Academic papers
- Structured documents
- Page-specific references
- Reports with sections

## ❌ Not Ideal For
- Unstructured text
- Documents without headers
- Mixed content types
