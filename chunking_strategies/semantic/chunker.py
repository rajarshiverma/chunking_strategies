"""
Semantic chunking functions.

This module provides functions to chunk text based on semantic similarity,
grouping related sentences together.
"""

from typing import List, Optional, Tuple
import numpy as np


def chunk_by_similarity(
    text: str,
    similarity_threshold: float = 0.5,
    min_chunk_size: int = 100,
    max_chunk_size: int = 2000,
    model_name: str = "sentence-transformers/all-MiniLM-L6-v2"
) -> List[str]:
    """
    Split text into chunks based on semantic similarity between sentences.

    Args:
        text: Input text from PyPDF or other sources
        similarity_threshold: Threshold for grouping similar sentences (0-1)
        min_chunk_size: Minimum characters per chunk
        max_chunk_size: Maximum characters per chunk
        model_name: Sentence transformer model to use

    Returns:
        List of semantically coherent text chunks
    """
    try:
        from sentence_transformers import SentenceTransformer
        from sklearn.metrics.pairwise import cosine_similarity
    except ImportError:
        raise ImportError(
            "sentence-transformers and scikit-learn are required for semantic chunking. "
            "Install with: pip install sentence-transformers scikit-learn"
        )

    if not text:
        return []

    # Split into sentences
    sentences = _split_into_sentences(text)

    if len(sentences) <= 1:
        return [text]

    # Load model and compute embeddings
    model = SentenceTransformer(model_name)
    embeddings = model.encode(sentences)

    # Calculate similarity between consecutive sentences
    similarities = []
    for i in range(len(embeddings) - 1):
        sim = cosine_similarity(
            embeddings[i].reshape(1, -1),
            embeddings[i + 1].reshape(1, -1)
        )[0][0]
        similarities.append(sim)

    # Group sentences based on similarity
    chunks = []
    current_chunk = [sentences[0]]
    current_size = len(sentences[0])

    for i in range(len(similarities)):
        next_sentence = sentences[i + 1]
        next_size = len(next_sentence)

        # Check if we should start a new chunk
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

    # Add the last chunk
    if current_chunk:
        chunks.append(" ".join(current_chunk))

    return chunks


def _split_into_sentences(text: str) -> List[str]:
    """
    Split text into sentences.

    Args:
        text: Input text

    Returns:
        List of sentences
    """
    try:
        import nltk
        try:
            nltk.data.find('tokenizers/punkt')
        except LookupError:
            nltk.download('punkt', quiet=True)

        sentences = nltk.sent_tokenize(text)
    except ImportError:
        # Fallback: simple sentence splitting
        import re
        sentences = re.split(r'[.!?]+\s+', text)
        sentences = [s.strip() for s in sentences if s.strip()]

    return sentences


def semantic_chunker(
    data: str,
    similarity_threshold: float = 0.5,
    min_chunk_size: int = 100,
    max_chunk_size: int = 2000,
    model_name: str = "sentence-transformers/all-MiniLM-L6-v2"
) -> List[str]:
    """
    Main entry point for semantic chunking.

    Args:
        data: Input text data (from PyPDF extraction)
        similarity_threshold: Similarity threshold for grouping (0-1, lower = more splitting)
        min_chunk_size: Minimum characters per chunk
        max_chunk_size: Maximum characters per chunk
        model_name: Sentence transformer model name

    Returns:
        List of semantically coherent chunks

    Example:
        >>> from pypdf import PdfReader
        >>> reader = PdfReader("document.pdf")
        >>> text = "".join(page.extract_text() for page in reader.pages)
        >>> chunks = semantic_chunker(
        ...     text,
        ...     similarity_threshold=0.5,
        ...     max_chunk_size=1500
        ... )

    Notes:
        - Higher similarity_threshold = fewer, larger chunks
        - Lower similarity_threshold = more, smaller chunks
        - Chunks maintain semantic coherence
        - First call downloads the sentence transformer model
    """
    return chunk_by_similarity(
        data,
        similarity_threshold=similarity_threshold,
        min_chunk_size=min_chunk_size,
        max_chunk_size=max_chunk_size,
        model_name=model_name
    )
