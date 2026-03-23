"""
Standalone Recursive Chunking Functions

Copy-paste these functions directly into your project - no package installation needed!
Only requires: pypdf
"""

from typing import List, Optional


DEFAULT_SEPARATORS = ["\n\n", "\n", ". ", "? ", "! ", "; ", ", ", " ", ""]


def recursive_text_splitter(
    text: str,
    chunk_size: int = 1000,
    overlap: int = 200,
    separators: Optional[List[str]] = None,
    keep_separator: bool = True
) -> List[str]:
    """
    Recursively split text using hierarchical separators.

    Args:
        text: Input text from PyPDF
        chunk_size: Maximum chunk size in characters
        overlap: Characters to overlap between chunks
        separators: List of separators (defaults to paragraph→sentence→word)
        keep_separator: Whether to keep separators in output

    Returns:
        List of text chunks

    Example:
        >>> from pypdf import PdfReader
        >>> reader = PdfReader("doc.pdf")
        >>> text = "".join(page.extract_text() for page in reader.pages)
        >>> chunks = recursive_text_splitter(text, chunk_size=1000, overlap=200)
    """
    if separators is None:
        separators = DEFAULT_SEPARATORS

    if not text:
        return []

    if len(text) <= chunk_size:
        return [text]

    # Try each separator
    for i, separator in enumerate(separators):
        if separator == "":
            # Base case: split by characters with overlap
            chunks = []
            start = 0
            while start < len(text):
                end = start + chunk_size
                chunks.append(text[start:end])
                start += chunk_size - overlap
            return chunks

        if separator in text:
            splits = text.split(separator)

            # Reconstruct with separator
            if keep_separator and separator:
                splits = [
                    split + separator if j < len(splits) - 1 else split
                    for j, split in enumerate(splits)
                ]

            # Merge splits into chunks
            chunks = []
            current_chunk = ""

            for split in splits:
                if len(current_chunk) + len(split) <= chunk_size:
                    current_chunk += split
                else:
                    if current_chunk:
                        chunks.append(current_chunk)

                    # Recursively chunk if split is too large
                    if len(split) > chunk_size:
                        sub_chunks = recursive_text_splitter(
                            split, chunk_size, overlap,
                            separators[i + 1:], keep_separator
                        )
                        chunks.extend(sub_chunks)
                        current_chunk = ""
                    else:
                        current_chunk = split

            if current_chunk:
                chunks.append(current_chunk)

            # Add overlap
            if overlap > 0 and len(chunks) > 1:
                overlapped = [chunks[0]]
                for i in range(1, len(chunks)):
                    prev_overlap = chunks[i-1][-overlap:] if len(chunks[i-1]) >= overlap else chunks[i-1]
                    overlapped.append(prev_overlap + chunks[i])
                return overlapped

            return chunks

    # Fallback
    chunks = []
    start = 0
    while start < len(text):
        end = start + chunk_size
        chunks.append(text[start:end])
        start += chunk_size - overlap
    return chunks


# Example usage:
if __name__ == "__main__":
    sample_text = """First paragraph with some content.
This is still the first paragraph.

Second paragraph starts here.
It has multiple sentences.

Third paragraph.
"""

    chunks = recursive_text_splitter(sample_text, chunk_size=100, overlap=20)
    print(f"Created {len(chunks)} chunks")
    for i, chunk in enumerate(chunks):
        print(f"\nChunk {i}: {chunk[:50]}...")
