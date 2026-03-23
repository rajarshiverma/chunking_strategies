# Chunking Strategies - Quick Comparison

Choose the right strategy by seeing actual chunking examples side-by-side.

## 📝 Sample Document

```
Introduction to Machine Learning

Machine learning is a subset of artificial intelligence. It enables systems to learn
from data without explicit programming. Deep learning uses neural networks.

Applications of ML

Natural language processing helps computers understand human language. Computer
vision allows machines to interpret visual information. These technologies are
transforming industries worldwide.
```

---

## Strategy 1: Fixed-Size (chunk_size=100)

**Simple character count splitting**

```
Chunk 1 (100 chars):
"Introduction to Machine Learning

Machine learning is a subset of artificial intelligence. It en"

Chunk 2 (100 chars):
"ables systems to learn
from data without explicit programming. Deep learning uses neural networks.

Ap"

Chunk 3 (100 chars):
"plications of ML

Natural language processing helps computers understand human language. Computer
vi"

Chunk 4 (79 chars):
"sion allows machines to interpret visual information. These technologies are..."
```

✅ Use when: Token limits matter (embeddings)
❌ Avoid when: Need readable boundaries

---

## Strategy 2: Recursive (chunk_size=100)

**Respects paragraphs and sentences**

```
Chunk 1 (96 chars):
"Introduction to Machine Learning

Machine learning is a subset of artificial intelligence."

Chunk 2 (103 chars):
"It enables systems to learn from data without explicit programming. Deep learning uses neural networks."

Chunk 3 (88 chars):
"Applications of ML

Natural language processing helps computers understand human language."

Chunk 4 (87 chars):
"Computer vision allows machines to interpret visual information. These technologies are..."
```

✅ Use when: General documents (BEST DEFAULT)
❌ Avoid when: Need topic-based grouping

---

## Strategy 3: Semantic (similarity_threshold=0.5)

**Groups by meaning, not size**

```
Chunk 1 (AI/ML concepts):
"Introduction to Machine Learning

Machine learning is a subset of artificial intelligence. It enables systems to learn
from data without explicit programming. Deep learning uses neural networks."

Chunk 2 (Applications):
"Applications of ML

Natural language processing helps computers understand human language. Computer
vision allows machines to interpret visual information. These technologies are
transforming industries worldwide."
```

✅ Use when: Topic coherence matters
❌ Avoid when: Need predictable sizes

---

## Strategy 4: Document-Based (by structure)

**Splits by headings**

```
Chunk 1:
{
  "section": "Introduction to Machine Learning",
  "text": "Machine learning is a subset of artificial intelligence. It enables systems to learn
from data without explicit programming. Deep learning uses neural networks."
}

Chunk 2:
{
  "section": "Applications of ML",
  "text": "Natural language processing helps computers understand human language. Computer
vision allows machines to interpret visual information. These technologies are
transforming industries worldwide."
}
```

✅ Use when: Structured documents
❌ Avoid when: No clear headings

---

## Strategy 5: Metadata-Rich

**Includes page numbers, headings, navigation**

```
Chunk 1:
{
  "chunk_id": 0,
  "text": "Introduction to Machine Learning\n\nMachine learning is a subset...",
  "page_start": 1,
  "page_end": 1,
  "heading": "Introduction to Machine Learning",
  "prev_chunk_id": null,
  "next_chunk_id": 1
}

Chunk 2:
{
  "chunk_id": 1,
  "text": "Applications of ML\n\nNatural language processing...",
  "page_start": 1,
  "page_end": 1,
  "heading": "Applications of ML",
  "prev_chunk_id": 0,
  "next_chunk_id": null
}
```

✅ Use when: Need citations or references
❌ Avoid when: Simple chunking is enough

---

## 📊 Real-World Example: Financial Report

**Input:** 50-page PDF with text, tables, and charts

### Fixed-Size Output
```
100 chunks of ~500 chars each
❌ Tables broken across chunks
❌ Sentences cut off mid-way
✅ Consistent sizes
```

### Recursive Output
```
85 chunks (varying sizes)
✅ Sentences intact
✅ Paragraphs preserved
❌ Tables still mixed with text
```

### Semantic Output
```
45 chunks (grouped by topic)
✅ Revenue discussion grouped
✅ Risk analysis grouped
❌ Slower processing
```

### Table Chunking Output
```
12 table chunks extracted separately
✅ Financial tables preserved
✅ Structure maintained
✅ Can process as data
```

### Metadata-Rich Output
```
75 chunks with full metadata
✅ Page numbers tracked
✅ Section headers preserved
✅ Easy citations
```

---

## 🎯 Decision Tree

```
START: Need to chunk a PDF?
│
├─ Has lots of tables?
│  └─ YES → Use Table Chunking
│  └─ NO → Continue
│
├─ Need page numbers/citations?
│  └─ YES → Use Metadata-Rich
│  └─ NO → Continue
│
├─ Has code examples?
│  └─ YES → Use Code Chunking
│  └─ NO → Continue
│
├─ Multiple distinct topics?
│  └─ YES → Use Semantic
│  └─ NO → Continue
│
├─ Has clear sections/headers?
│  └─ YES → Use Document-Based
│  └─ NO → Continue
│
├─ Need exact token count?
│  └─ YES → Use Fixed-Size (tokens)
│  └─ NO → Use Recursive (DEFAULT)
```

---

## 📈 Performance Comparison

| Strategy | Speed | Memory | Accuracy | Complexity |
|----------|-------|--------|----------|------------|
| Fixed-Size | ⚡⚡⚡ | ✅ Low | ⭐⭐ | Simple |
| Recursive | ⚡⚡⚡ | ✅ Low | ⭐⭐⭐⭐ | Simple |
| Semantic | ⚡ | ❌ High | ⭐⭐⭐⭐⭐ | Complex |
| Document | ⚡⚡ | ✅ Low | ⭐⭐⭐⭐ | Medium |
| Table | ⚡⚡ | ✅ Medium | ⭐⭐⭐⭐ | Medium |
| Code | ⚡⚡⚡ | ✅ Low | ⭐⭐⭐⭐ | Medium |
| Metadata-Rich | ⚡⚡ | ✅ Low | ⭐⭐⭐⭐⭐ | Medium |

---

## 🏆 Recommended Defaults

1. **Don't know what to choose?** → Start with **Recursive**
2. **Academic/Research paper?** → **Metadata-Rich**
3. **Financial/Data report?** → **Table Chunking**
4. **Technical documentation?** → **Code Chunking**
5. **Multi-topic document?** → **Semantic**
6. **Embedding model with limits?** → **Fixed-Size (tokens)**

---

## 💡 Pro Tips

### Combine Strategies
```python
# Extract tables separately, chunk text with recursive
tables = table_chunker("report.pdf")
text_chunks = recursive_text_splitter(text, chunk_size=1000)

all_chunks = {
    "tables": tables,
    "text": text_chunks
}
```

### Try Multiple Strategies
```python
# Test different strategies on same document
fixed = chunk_by_characters(text, chunk_size=1000)
recursive = recursive_text_splitter(text, chunk_size=1000)
semantic = semantic_chunker(text, max_chunk_size=1000)

print(f"Fixed: {len(fixed)} chunks")
print(f"Recursive: {len(recursive)} chunks")
print(f"Semantic: {len(semantic)} chunks")

# Choose what works best for your use case
```
