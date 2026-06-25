"""
Ingest-Pipeline: PDF laden → chunken → embedden → ChromaDB speichern
"""
from __future__ import annotations

import hashlib
import sys
from pathlib import Path

import chromadb
from langchain_community.document_loaders import PyPDFLoader
from langchain_core.documents import Document
from langchain_ollama import OllamaEmbeddings

from rag.chunking import fixed_size, recursive, semantic, sentence_window

CHROMA_PATH = Path(__file__).parent.parent / ".chromadb"
EMBED_MODEL = "nomic-embed-text"
OLLAMA_BASE_URL = "http://localhost:11434"


def _get_embedder() -> OllamaEmbeddings:
    return OllamaEmbeddings(model=EMBED_MODEL, base_url=OLLAMA_BASE_URL)


def _collection_name(pdf_path: Path, method: str) -> str:
    # ChromaDB-Collection-Name: <stem>__<method> (max 63 Zeichen, nur alphanumerisch + _-)
    name = f"{pdf_path.stem}__{method}"
    name = "".join(c if c.isalnum() or c in "_-" else "_" for c in name)
    return name[:63]


def _load_pdf(pdf_path: Path) -> list[Document]:
    loader = PyPDFLoader(str(pdf_path))
    docs = loader.load()
    for doc in docs:
        doc.metadata["source"] = pdf_path.name
    return docs


def _chunk(docs: list[Document], method: str, embedder: OllamaEmbeddings) -> list[Document]:
    if method == "fixed_size":
        return fixed_size.chunk(docs)
    elif method == "recursive":
        return recursive.chunk(docs)
    elif method == "semantic":
        def embed_fn(texts: list[str]) -> list:
            return embedder.embed_documents(texts)
        return semantic.chunk(docs, embed_fn=embed_fn)
    elif method == "sentence_window":
        return sentence_window.chunk(docs)
    else:
        raise ValueError(f"Unbekannte Chunking-Methode: {method!r}. "
                         f"Gültig: fixed_size, recursive, semantic, sentence_window")


def ingest(pdf_paths: list[Path], method: str) -> None:
    embedder = _get_embedder()
    client = chromadb.PersistentClient(path=str(CHROMA_PATH))

    for pdf_path in pdf_paths:
        if not pdf_path.exists():
            print(f"[!] Datei nicht gefunden: {pdf_path}", file=sys.stderr)
            continue

        print(f"[→] Lade {pdf_path.name} ...")
        docs = _load_pdf(pdf_path)
        print(f"    {len(docs)} Seite(n) geladen.")

        print(f"[→] Chunking mit Methode '{method}' ...")
        chunks = _chunk(docs, method, embedder)
        print(f"    {len(chunks)} Chunk(s) erzeugt.")

        col_name = _collection_name(pdf_path, method)
        # Collection neu erstellen, um doppelten Ingest zu vermeiden
        try:
            client.delete_collection(col_name)
        except Exception:
            pass
        collection = client.create_collection(
            name=col_name,
            metadata={"hnsw:space": "cosine"},
        )

        print(f"[→] Embeddings berechnen und in ChromaDB speichern (Collection: {col_name}) ...")
        texts = []
        metadatas = []
        ids = []

        for chunk in chunks:
            # Für sentence_window: Kontext-Fenster als Embedding-Text nutzen? Nein –
            # Embedding = der einzelne Satz; Kontext wird nur beim Retrieval geliefert.
            texts.append(chunk.page_content)
            metadatas.append({k: str(v) for k, v in chunk.metadata.items()})
            doc_id = hashlib.md5(
                f"{col_name}_{chunk.metadata.get('chunk_index', 0)}".encode()
            ).hexdigest()
            ids.append(doc_id)

        # In Batches embedden (ChromaDB-Limit)
        batch_size = 50
        for i in range(0, len(texts), batch_size):
            batch_texts = texts[i:i + batch_size]
            batch_meta = metadatas[i:i + batch_size]
            batch_ids = ids[i:i + batch_size]
            batch_embeddings = embedder.embed_documents(batch_texts)
            collection.add(
                embeddings=batch_embeddings,
                documents=batch_texts,
                metadatas=batch_meta,
                ids=batch_ids,
            )
            print(f"    Batch {i // batch_size + 1}: {len(batch_texts)} Chunks gespeichert.")

        print(f"[✓] {pdf_path.name} erfolgreich ingested ({len(chunks)} Chunks).\n")
