"""
Standalone Semantic Chunking Functions

Copy-paste these functions directly into your project!
Requires: pip install sentence-transformers scikit-learn nltk
"""

from typing import List
import re


def split_into_sentences(text: str) -> List[str]:
    """Simple sentence splitter (fallback if nltk not available)."""
    try:
        import nltk
        try:
            nltk.data.find('tokenizers/punkt')
        except LookupError:
            nltk.download('punkt', quiet=True)
        return nltk.sent_tokenize(text)
    except ImportError:
        # Fallback: regex-based splitting
        sentences = re.split(r'[.!?]+\s+', text)
        return [s.strip() for s in sentences if s.strip()]


def semantic_chunker(
    text: str,
    similarity_threshold: float = 0.5,
    min_chunk_size: int = 100,
    max_chunk_size: int = 2000,
    model_name: str = "sentence-transformers/all-MiniLM-L6-v2"
) -> List[str]:
    """
    Split text into semantically coherent chunks.

    Args:
        text: Input text from PyPDF
        similarity_threshold: Threshold for grouping sentences (0-1)
        min_chunk_size: Minimum characters per chunk
        max_chunk_size: Maximum characters per chunk
        model_name: Sentence transformer model

    Returns:
        List of semantically coherent chunks

    Example:
        >>> from pypdf import PdfReader
        >>> reader = PdfReader("doc.pdf")
        >>> text = "".join(page.extract_text() for page in reader.pages)
        >>> chunks = semantic_chunker(text, similarity_threshold=0.5)
    """
    try:
        from sentence_transformers import SentenceTransformer
        from sklearn.metrics.pairwise import cosine_similarity
    except ImportError:
        raise ImportError(
            "Required: pip install sentence-transformers scikit-learn"
        )

    if not text:
        return []

    sentences = split_into_sentences(text)

    if len(sentences) <= 1:
        return [text]

    # Compute embeddings
    model = SentenceTransformer(model_name)
    embeddings = model.encode(sentences)

    # Calculate similarities
    similarities = []
    for i in range(len(embeddings) - 1):
        sim = cosine_similarity(
            embeddings[i].reshape(1, -1),
            embeddings[i + 1].reshape(1, -1)
        )[0][0]
        similarities.append(sim)

    # Group sentences
    chunks = []
    current_chunk = [sentences[0]]
    current_size = len(sentences[0])

    for i in range(len(similarities)):
        next_sentence = sentences[i + 1]
        next_size = len(next_sentence)

        should_split = (
            similarities[i] < similarity_threshold or
            current_size + next_size > max_chunk_size
        )

        if should_split and current_size >= min_chunk_size:
            chunks.append(" ".join(current_chunk))
            current_chunk = [next_sentence]
            current_size = next_size
        else:
            current_chunk.append(next_sentence)
            current_size += next_size

    if current_chunk:
        chunks.append(" ".join(current_chunk))

    return chunks


# Example usage:
if __name__ == "__main__":
    sample_text = """
    Machine learning is transforming technology. AI systems are becoming more capable.
    The weather today is sunny. Tomorrow will be cloudy.
    Python is a popular programming language. It's used for data science.
    """

    try:
        chunks = semantic_chunker(sample_text, similarity_threshold=0.4)
        print(f"Created {len(chunks)} semantic chunks")
        for i, chunk in enumerate(chunks):
            print(f"\nChunk {i}: {chunk}")
    except ImportError as e:
        print(f"Install dependencies: {e}")
