# Metadata-Rich Chunking

Preserve page numbers, sections, headings, and subheadings for citations and navigation.

## 📊 Sample Data

```
PDF (3 pages):

Page 1:
"# Research Paper: AI in Healthcare

## 1. Introduction
Artificial intelligence is transforming healthcare..."

Page 2:
"## 2. Methodology

### 2.1 Data Collection
We collected data from 500 hospitals..."

Page 3:
"## 3. Results
The model achieved 95% accuracy.

### 3.1 Performance Analysis
Detailed metrics are shown below..."
```

## 🔄 How It Chunks (chunk_size=200)

```python
chunks = metadata_rich_chunker("paper.pdf", chunk_size=200, overlap=50)
```

**Output:**
```
Chunk 0:
{
  "chunk_id": 0,
  "text": "# Research Paper: AI in Healthcare\n\n## 1. Introduction\nArtificial intelligence is transforming healthcare...",
  "page_start": 1,
  "page_end": 1,
  "total_pages": 3,
  "section": None,
  "heading": "Research Paper: AI in Healthcare",
  "subheading": "1. Introduction",
  "char_start": 0,
  "char_end": 200,
  "chunk_size": 200,
  "prev_chunk_id": null,
  "next_chunk_id": 1,
  "document_title": "Research Paper: AI in Healthcare"
}

Chunk 1:
{
  "chunk_id": 1,
  "text": "## 2. Methodology\n\n### 2.1 Data Collection\nWe collected data from 500 hospitals...",
  "page_start": 2,
  "page_end": 2,
  "total_pages": 3,
  "section": None,
  "heading": "2. Methodology",
  "subheading": "2.1 Data Collection",
  "char_start": 150,
  "char_end": 350,
  "chunk_size": 200,
  "prev_chunk_id": 0,
  "next_chunk_id": 2,
  "document_title": "Research Paper: AI in Healthcare"
}

Chunk 2:
{
  "chunk_id": 2,
  "text": "## 3. Results\nThe model achieved 95% accuracy.\n\n### 3.1 Performance Analysis...",
  "page_start": 3,
  "page_end": 3,
  "total_pages": 3,
  "section": None,
  "heading": "3. Results",
  "subheading": "3.1 Performance Analysis",
  "char_start": 300,
  "char_end": 500,
  "chunk_size": 200,
  "prev_chunk_id": 1,
  "next_chunk_id": null,
  "document_title": "Research Paper: AI in Healthcare"
}
```

## 🎯 Use Cases

### 1. Create Citations

```python
chunks = metadata_rich_chunker("textbook.pdf")

for chunk in chunks:
    citation = f"{chunk['document_title']}, pp. {chunk['page_start']}"
    if chunk['section']:
        citation += f", {chunk['section']}"

    print(f"Citation: {citation}")
    print(f"Text: {chunk['text'][:100]}...")
```

**Output:**
```
Citation: Research Paper: AI in Healthcare, pp. 1
Text: Artificial intelligence is transforming healthcare...

Citation: Research Paper: AI in Healthcare, pp. 2, 2. Methodology
Text: We collected data from 500 hospitals...

Citation: Research Paper: AI in Healthcare, pp. 3, 3. Results
Text: The model achieved 95% accuracy...
```

### 2. Navigate Document

```python
chunks = metadata_rich_chunker("manual.pdf")

# Find specific section
intro_chunks = [c for c in chunks if c['heading'] and 'Introduction' in c['heading']]
print(f"Introduction found on pages: {intro_chunks[0]['page_start']}-{intro_chunks[-1]['page_end']}")

# Build table of contents
toc = {}
for chunk in chunks:
    if chunk['heading'] and chunk['heading'] not in toc:
        toc[chunk['heading']] = chunk['page_start']

for heading, page in toc.items():
    print(f"{heading}: page {page}")
```

### 3. Context-Aware Retrieval

```python
chunks = metadata_rich_chunker("research.pdf")

# Get chunk with neighbors for context
def get_with_context(chunk_id):
    chunk = chunks[chunk_id]
    prev_chunk = chunks[chunk['prev_chunk_id']] if chunk['prev_chunk_id'] else None
    next_chunk = chunks[chunk['next_chunk_id']] if chunk['next_chunk_id'] else None

    return {
        "main": chunk,
        "before": prev_chunk,
        "after": next_chunk
    }
```

## 💡 Quick Usage

```python
# From PDF
chunks = metadata_rich_chunker("document.pdf", chunk_size=1000, overlap=200)

# From text
from pypdf import PdfReader
reader = PdfReader("doc.pdf")
text = "".join(page.extract_text() for page in reader.pages)
chunks = metadata_rich_chunker(text, method="text")

# Access metadata
for chunk in chunks:
    print(f"Chunk {chunk['chunk_id']}")
    print(f"Pages {chunk['page_start']}-{chunk['page_end']}")
    print(f"Section: {chunk['heading']}")
    print(f"Subsection: {chunk['subheading']}")
```

## 📋 Metadata Fields

Every chunk contains:
- `chunk_id` - Unique identifier
- `page_start`, `page_end` - Page range
- `heading` - Main heading (e.g., "Chapter 1")
- `subheading` - Subsection (e.g., "1.1 Background")
- `section` - Section identifier
- `char_start`, `char_end` - Character positions
- `prev_chunk_id`, `next_chunk_id` - Navigation
- `document_title` - Document name

## ✅ Best For
- Academic papers (citations needed)
- Legal documents (section tracking)
- Textbooks (chapter/page references)
- RAG with context awareness
- Document navigation

## ❌ Not Ideal For
- Simple chunking needs (overkill)
- When metadata isn't needed
