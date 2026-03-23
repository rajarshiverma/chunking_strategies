# Fixed-Size Chunking

Split text into chunks of fixed character or token count.

## 📊 Sample Data

```
Input Text (500 chars):
"Machine learning is a subset of artificial intelligence. It enables systems to learn
from data without explicit programming. Deep learning uses neural networks with multiple
layers. Natural language processing helps computers understand human language. Computer
vision allows machines to interpret visual information. Reinforcement learning trains
agents through rewards. Supervised learning uses labeled data. Unsupervised learning
finds patterns in unlabeled data."
```

## 🔄 How It Chunks

### Character-Based (chunk_size=150, overlap=30)

```python
chunks = chunk_by_characters(text, chunk_size=150, overlap=30)
```

**Output:**
```
Chunk 1 (150 chars):
"Machine learning is a subset of artificial intelligence. It enables systems to learn
from data without explicit programming. Deep learning uses"

Chunk 2 (150 chars):
"uses neural networks with multiple layers. Natural language processing helps computers
understand human language. Computer vision allows mac"

Chunk 3 (150 chars):
"lows machines to interpret visual information. Reinforcement learning trains agents
through rewards. Supervised learning uses labeled data. Un"

Chunk 4 (150 chars):
"data. Unsupervised learning finds patterns in unlabeled data."
```

### Token-Based (chunk_size=50, overlap=10)

```python
chunks = chunk_by_tokens(text, chunk_size=50, overlap=10)
```

**Output:** 3-4 chunks based on token count (more precise for language models)

## 💡 Quick Usage

```python
from pypdf import PdfReader

reader = PdfReader("document.pdf")
text = "".join(page.extract_text() for page in reader.pages)

# Character-based
chunks = chunk_by_characters(text, chunk_size=1000, overlap=200)

# Token-based (for GPT models)
chunks = chunk_by_tokens(text, chunk_size=512, overlap=50)
```

## ✅ Best For
- Embedding models with token limits
- Predictable chunk sizes
- Simple, fast chunking

## ❌ Not Ideal For
- Preserving sentence/paragraph boundaries
- Topic-based grouping
- Documents with structure
