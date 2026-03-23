# Recursive Chunking

Split text hierarchically: paragraphs → sentences → words → characters.

## 📊 Sample Data

```
Input Text:
"Chapter 1: Introduction

Machine learning has transformed technology. AI systems are becoming more capable
each year. The field continues to evolve rapidly.

Chapter 2: Methods

We used Python for implementation. The dataset contained 10,000 samples. Training
took approximately 5 hours. Results were validated using cross-validation.

Chapter 3: Results

Accuracy reached 95%. Precision was 93%. The model generalized well."
```

## 🔄 How It Chunks (chunk_size=120, overlap=20)

```python
chunks = recursive_text_splitter(text, chunk_size=120, overlap=20)
```

**Output:**
```
Chunk 1 (118 chars):
"Chapter 1: Introduction

Machine learning has transformed technology. AI systems are becoming more capable
each year."

Chunk 2 (117 chars):
"each year. The field continues to evolve rapidly.

Chapter 2: Methods

We used Python for implementation."

Chunk 3 (120 chars):
"implementation. The dataset contained 10,000 samples. Training took approximately 5 hours. Results were validated"

Chunk 4 (115 chars):
"were validated using cross-validation.

Chapter 3: Results

Accuracy reached 95%. Precision was 93%."

Chunk 5 (35 chars):
"93%. The model generalized well."
```

**Notice:** Tries to keep paragraphs together, respects sentence boundaries.

## 💡 Quick Usage

```python
from pypdf import PdfReader

reader = PdfReader("document.pdf")
text = "".join(page.extract_text() for page in reader.pages)

chunks = recursive_text_splitter(text, chunk_size=1000, overlap=200)
```

## ✅ Best For
- General documents
- Maintaining readability
- Natural text boundaries
- **Good default choice**

## ❌ Not Ideal For
- Token-limited embeddings (use fixed-size)
- Topic-based grouping (use semantic)
