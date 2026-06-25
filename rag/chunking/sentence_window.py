"""
Chunking Methode 4: Sentence-Window Chunking
Jeder Satz wird einzeln eingebettet (für präzises Retrieval).
Beim Retrieval wird jedoch ein Kontext-Fenster (±window_size Sätze)
zurückgegeben, damit der LLM ausreichend Kontext erhält.
"""
from __future__ import annotations
import re
from langchain_core.documents import Document


def _split_into_sentences(text: str) -> list[str]:
    sentences = re.split(r'(?<=[.!?])\s+', text.strip())
    return [s for s in sentences if len(s.strip()) > 10]


def chunk(docs: list[Document], window_size: int = 2) -> list[Document]:
    """
    Erzeugt Chunks mit:
      - page_content: der einzelne Satz (für Embedding)
      - metadata['window_context']: Satz + window_size Nachbarsätze (für LLM-Kontext)
    """
    chunks = []
    chunk_index = 0

    for doc in docs:
        sentences = _split_into_sentences(doc.page_content)
        for i, sentence in enumerate(sentences):
            start = max(0, i - window_size)
            end = min(len(sentences), i + window_size + 1)
            window_context = " ".join(sentences[start:end])

            new_doc = Document(
                page_content=sentence,
                metadata={
                    **doc.metadata,
                    "chunk_index": chunk_index,
                    "chunking_method": "sentence_window",
                    "window_context": window_context,
                    "window_size": window_size,
                },
            )
            chunks.append(new_doc)
            chunk_index += 1

    return chunks
