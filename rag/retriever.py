"""
Retriever: Similarity Search gegen ChromaDB
"""
from __future__ import annotations

from pathlib import Path

import chromadb
from langchain_ollama import OllamaEmbeddings

CHROMA_PATH = Path(__file__).parent.parent / ".chromadb"
EMBED_MODEL = "nomic-embed-text"
OLLAMA_BASE_URL = "http://localhost:11434"


def _collection_name(pdf_name: str, method: str) -> str:
    stem = Path(pdf_name).stem
    name = f"{stem}__{method}"
    name = "".join(c if c.isalnum() or c in "_-" else "_" for c in name)
    return name[:63]


def retrieve(
    query: str,
    pdf_names: list[str],
    method: str,
    top_k: int = 4,
) -> list[dict]:
    """
    Gibt eine Liste von Ergebnis-Dicts zurück:
      { 'text': str, 'source': str, 'page': str, 'method': str, 'distance': float }
    """
    embedder = OllamaEmbeddings(model=EMBED_MODEL, base_url=OLLAMA_BASE_URL)
    client = chromadb.PersistentClient(path=str(CHROMA_PATH))

    query_embedding = embedder.embed_query(query)
    results = []

    for pdf_name in pdf_names:
        col_name = _collection_name(pdf_name, method)
        try:
            collection = client.get_collection(col_name)
        except Exception:
            print(f"[!] Collection '{col_name}' nicht gefunden. Bitte zuerst ingest ausführen.")
            continue

        res = collection.query(
            query_embeddings=[query_embedding],
            n_results=min(top_k, collection.count()),
            include=["documents", "metadatas", "distances"],
        )

        for doc, meta, dist in zip(
            res["documents"][0], res["metadatas"][0], res["distances"][0]
        ):
            # Für sentence_window: Kontext-Fenster als Antworttext verwenden
            text = meta.get("window_context", doc) if method == "sentence_window" else doc
            results.append({
                "text": text,
                "source": meta.get("source", pdf_name),
                "page": meta.get("page", "?"),
                "method": meta.get("chunking_method", method),
                "distance": round(dist, 4),
            })

    # Nach Distanz sortieren (niedrigste = ähnlichste)
    results.sort(key=lambda x: x["distance"])
    return results[:top_k]
