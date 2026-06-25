"""
Interaktiver CLI-Chat-Loop mit Ollama + RAG
"""
from __future__ import annotations

from pathlib import Path

from langchain_ollama import ChatOllama
from langchain_core.messages import HumanMessage, SystemMessage

from rag.retriever import retrieve

LLM_MODEL = "llama3.2:3b"
OLLAMA_BASE_URL = "http://localhost:11434"

SYSTEM_PROMPT = (
    "Du bist ein hilfreicher Assistent. Beantworte die Fragen des Nutzers "
    "ausschließlich auf Basis der bereitgestellten Kontext-Dokumente. "
    "Falls die Antwort nicht im Kontext enthalten ist, sage das klar. "
    "Antworte auf Deutsch, präzise und strukturiert."
)


def _build_prompt(query: str, context_chunks: list[dict]) -> str:
    context_parts = []
    for i, chunk in enumerate(context_chunks, 1):
        context_parts.append(
            f"[Quelle {i}: {chunk['source']}, Seite {chunk['page']}]\n{chunk['text']}"
        )
    context_str = "\n\n".join(context_parts)
    return (
        f"Kontext-Dokumente:\n\n{context_str}\n\n"
        f"Frage: {query}"
    )


def _print_sources(chunks: list[dict]) -> None:
    print("\n  📄 Quellen:")
    seen = set()
    for c in chunks:
        key = (c["source"], c["page"])
        if key not in seen:
            seen.add(key)
            print(f"     • {c['source']}, Seite {c['page']}  (Distanz: {c['distance']})")


def chat(pdf_paths: list[Path], method: str, top_k: int = 4, llm_model: str = LLM_MODEL) -> None:
    pdf_names = [p.name for p in pdf_paths]
    llm = ChatOllama(model=llm_model, base_url=OLLAMA_BASE_URL)

    print("\n" + "═" * 60)
    print("  RAG Chat – Ollama + ChromaDB")
    print(f"  PDFs      : {', '.join(pdf_names)}")
    print(f"  Chunking  : {method}")
    print(f"  LLM-Modell: {llm_model}")
    print("  Beenden   : 'exit' oder Ctrl-C")
    print("═" * 60 + "\n")

    while True:
        try:
            query = input("Du: ").strip()
        except (KeyboardInterrupt, EOFError):
            print("\n[Chat beendet]")
            break

        if not query:
            continue
        if query.lower() in {"exit", "quit", "beenden"}:
            print("[Chat beendet]")
            break

        print("[Suche relevante Abschnitte ...]")
        chunks = retrieve(query, pdf_names, method, top_k=top_k)

        if not chunks:
            print("Assistent: Keine relevanten Abschnitte gefunden.\n")
            continue

        prompt = _build_prompt(query, chunks)
        messages = [
            SystemMessage(content=SYSTEM_PROMPT),
            HumanMessage(content=prompt),
        ]

        print("Assistent: ", end="", flush=True)
        for token in llm.stream(messages):
            print(token.content, end="", flush=True)
        print()

        _print_sources(chunks)
        print()
