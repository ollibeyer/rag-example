# RAG-Beispiel mit Ollama & ChromaDB

Minimales, vollständiges **Retrieval-Augmented Generation (RAG)** System – lokal, keine Cloud, keine API-Keys.

- **LLM:** Ollama (lokal) – standardmäßig `llama3.2:3b`
- **Embeddings:** `nomic-embed-text` via Ollama
- **Vektordatenbank:** ChromaDB (lokal, persistent)
- **PDFs:** laden, chunken, embedden, chatten

---

## Voraussetzungen

- [Ollama](https://ollama.com/) installiert und gestartet
- Python 3.12+ mit bestehendem venv (`.venv/`)
- Modelle verfügbar: `ollama pull nomic-embed-text && ollama pull llama3.2:3b`

## Setup

```bash
# Dependencies installieren
.venv/bin/pip install -r requirements.txt

# Beispiel-PDFs generieren (optional)
.venv/bin/python generate_docs.py
```

---

## Verwendung

### 1. PDFs indexieren (Ingest)

```bash
# Ein PDF mit der Standard-Methode (recursive)
.venv/bin/python main.py ingest docs/ki_grundlagen.pdf

# Mehrere PDFs mit expliziter Chunking-Methode
.venv/bin/python main.py ingest docs/ki_grundlagen.pdf docs/klimawandel_fakten.pdf --chunking semantic

# Alle PDFs mit sentence_window
.venv/bin/python main.py ingest docs/*.pdf --chunking sentence_window
```

### 2. Interaktiven Chat starten

```bash
# Chat über ein PDF
.venv/bin/python main.py chat docs/ki_grundlagen.pdf --chunking recursive

# Chat über mehrere PDFs mit mehr Kontext
.venv/bin/python main.py chat docs/ki_grundlagen.pdf docs/klimawandel_fakten.pdf --chunking semantic --top-k 6

# Anderes Ollama-Modell verwenden
.venv/bin/python main.py chat docs/ki_grundlagen.pdf --model qwen2.5:7b-instruct
```

> ⚠️ `--chunking` beim Chat muss zur beim Ingest verwendeten Methode passen!

---

## Chunking-Methoden

| Methode | Flag | Chunks (ki_grundlagen.pdf) | Beschreibung |
|---|---|---|---|
| Fixed-Size | `fixed_size` | ~9 | Gleichmäßige Blöcke à 500 Zeichen mit 50 Zeichen Overlap. Einfachste Methode, ignoriert Satzgrenzen. |
| Recursive Split | `recursive` | ~9 | Hierarchisches Splitting: `\n\n` → `\n` → `. ` → ` `. Respektiert natürliche Textgrenzen. **Empfohlen als Standard.** |
| Semantic | `semantic` | ~6 | Splits dort, wo Embedding-Distanz zwischen Sätzen hoch ist (Percentile-Methode). Kontextuell kohärente Chunks. |
| Sentence Window | `sentence_window` | ~39 | Jeder Satz = 1 Chunk (für präzises Retrieval). Beim Antworten wird ein Kontextfenster von ±2 Sätzen geliefert. |

### Wann welche Methode?

- **Fixed-Size:** Baseline, schnell, gut für strukturlose Texte
- **Recursive:** Allround-Lösung für die meisten Dokumente
- **Semantic:** Wissenschaftliche Texte, Bücher – wenn Themenabschnitte klar getrennt sind
- **Sentence-Window:** FAQs, Nachschlagewerke – wenn einzelne Fakten wichtig sind

---

## Projektstruktur

```
rag-example/
├── .venv/                        # Python-Virtualenv
├── .chromadb/                    # ChromaDB-Datenbank (wird automatisch erstellt)
├── docs/                         # PDF-Dokumente
│   ├── ki_grundlagen.pdf
│   ├── python_datenstrukturen.pdf
│   └── klimawandel_fakten.pdf
├── rag/
│   ├── chunking/
│   │   ├── fixed_size.py         # Methode 1
│   │   ├── recursive.py          # Methode 2
│   │   ├── semantic.py           # Methode 3
│   │   └── sentence_window.py    # Methode 4
│   ├── ingest.py                 # PDF → Chunks → ChromaDB
│   ├── retriever.py              # Similarity Search
│   └── chat.py                   # CLI-Chat-Loop
├── main.py                       # Einstiegspunkt
├── generate_docs.py              # Beispiel-PDFs erstellen
└── requirements.txt
```

---

## RAG-Architektur

```
┌─────────────────────────────────────────────────────┐
│                     INGEST                          │
│  PDF → PyPDF → Chunking-Methode → nomic-embed-text  │
│              → ChromaDB (persistent)                │
└─────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────┐
│                      CHAT                           │
│  Nutzerfrage → nomic-embed-text → ChromaDB Query    │
│             → Top-K Chunks → Prompt + Kontext       │
│             → Ollama LLM → Antwort + Quellenangabe  │
└─────────────────────────────────────────────────────┘
```
