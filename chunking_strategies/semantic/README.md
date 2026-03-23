# Semantic Chunking

Group sentences by semantic similarity (meaning-based).

## 📊 Sample Data

```
Input Text:
"Machine learning enables computers to learn from data. Deep learning uses neural networks.
AI systems are becoming more sophisticated.

The weather today is sunny and warm. Tomorrow will be rainy. The forecast predicts storms.

Python is a popular programming language. It's widely used in data science. Many developers
prefer Python for its simplicity."
```

## 🔄 How It Chunks (similarity_threshold=0.5)

```python
chunks = semantic_chunker(text, similarity_threshold=0.5, max_chunk_size=300)
```

**Output:**
```
Chunk 1 (AI/ML topic):
"Machine learning enables computers to learn from data. Deep learning uses neural networks.
AI systems are becoming more sophisticated."

Chunk 2 (Weather topic):
"The weather today is sunny and warm. Tomorrow will be rainy. The forecast predicts storms."

Chunk 3 (Python/Programming topic):
"Python is a popular programming language. It's widely used in data science. Many developers
prefer Python for its simplicity."
```

**Notice:** Automatically groups related sentences together, even if separated in original text.

## 🎯 Similarity Threshold Examples

### High Threshold (0.7) - Stricter grouping
```
Input: "Dogs are pets. Cats are animals. Birds can fly. Fish swim underwater."

Output:
Chunk 1: "Dogs are pets."
Chunk 2: "Cats are animals."
Chunk 3: "Birds can fly."
Chunk 4: "Fish swim underwater."
```

### Low Threshold (0.3) - Looser grouping
```
Output:
Chunk 1: "Dogs are pets. Cats are animals."
Chunk 2: "Birds can fly. Fish swim underwater."
```

## 💡 Quick Usage

```python
from pypdf import PdfReader

reader = PdfReader("document.pdf")
text = "".join(page.extract_text() for page in reader.pages)

# Group similar content
chunks = semantic_chunker(text, similarity_threshold=0.5, max_chunk_size=2000)

# Higher threshold = more chunks (stricter)
chunks = semantic_chunker(text, similarity_threshold=0.7)

# Lower threshold = fewer chunks (looser)
chunks = semantic_chunker(text, similarity_threshold=0.3)
```

## ✅ Best For
- Documents with multiple topics
- Question-answering systems
- Maintaining topic coherence
- Research papers

## ❌ Not Ideal For
- Very short documents
- First run (downloads ~80MB model)
- Real-time processing (slower)

## ⚠️ Note
First run downloads sentence-transformer model (~80MB). Subsequent runs are fast.
