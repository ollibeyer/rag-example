"""
Chunking Methode 3: Semantic Chunking
Splits dort, wo die Embedding-Distanz zwischen aufeinanderfolgenden Sätzen
einen Schwellwert überschreitet (Percentile-Methode).
Erzeugt kontextuell kohärente Chunks – teuer, aber inhaltlich präzise.
"""
from __future__ import annotations

import numpy as np
from langchain_core.documents import Document


def _cosine_similarity(a: np.ndarray, b: np.ndarray) -> float:
    return float(np.dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b) + 1e-10))


def _split_into_sentences(text: str) -> list[str]:
    import re
    sentences = re.split(r'(?<=[.!?])\s+', text.strip())
    return [s for s in sentences if s.strip()]


def chunk(
    docs: list[Document],
    embed_fn=None,
    breakpoint_percentile: int = 85,
    min_chunk_size: int = 100,
) -> list[Document]:
    """
    embed_fn: callable(list[str]) -> list[np.ndarray]
    Wird von ingest.py mit der Ollama-Embedding-Funktion befüllt.
    """
    if embed_fn is None:
        raise ValueError("semantic chunking benötigt eine embed_fn")

    chunks = []
    chunk_index = 0

    for doc in docs:
        sentences = _split_into_sentences(doc.page_content)
        if len(sentences) <= 1:
            doc.metadata.update({"chunk_index": chunk_index, "chunking_method": "semantic"})
            chunks.append(doc)
            chunk_index += 1
            continue

        embeddings = embed_fn(sentences)
        embeddings = [np.array(e) for e in embeddings]

        distances = [
            1.0 - _cosine_similarity(embeddings[i], embeddings[i + 1])
            for i in range(len(embeddings) - 1)
        ]

        threshold = np.percentile(distances, breakpoint_percentile)
        split_indices = [i + 1 for i, d in enumerate(distances) if d >= threshold]

        groups: list[list[str]] = []
        start = 0
        for idx in split_indices:
            groups.append(sentences[start:idx])
            start = idx
        groups.append(sentences[start:])

        for group in groups:
            text = " ".join(group)
            if len(text) < min_chunk_size and chunks:
                # Sehr kurze Chunks an vorherigen anhängen
                prev = chunks[-1]
                prev.page_content += " " + text
                continue
            new_doc = Document(
                page_content=text,
                metadata={**doc.metadata, "chunk_index": chunk_index, "chunking_method": "semantic"},
            )
            chunks.append(new_doc)
            chunk_index += 1

    return chunks
