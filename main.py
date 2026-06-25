#!/usr/bin/env python3
"""
main.py – Einstiegspunkt für das RAG-Beispiel

Verwendung:
  # PDFs in Vektordatenbank laden
  python main.py ingest docs/ki_grundlagen.pdf --chunking recursive
  python main.py ingest docs/*.pdf --chunking semantic

  # Interaktiven Chat starten
  python main.py chat docs/ki_grundlagen.pdf --chunking recursive
  python main.py chat docs/ki_grundlagen.pdf docs/klimawandel_fakten.pdf --chunking sentence_window

  # Chunking-Methoden: fixed_size | recursive | semantic | sentence_window
"""
import argparse
import logging
import os
import sys
from pathlib import Path

# Telemetrie und irrelevante Warnungen unterdrücken
os.environ.setdefault("ANONYMIZED_TELEMETRY", "False")
logging.getLogger("onnxruntime").setLevel(logging.ERROR)
logging.getLogger("chromadb").setLevel(logging.ERROR)


CHUNKING_METHODS = ["fixed_size", "recursive", "semantic", "sentence_window"]


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Minimales RAG-Beispiel mit Ollama und ChromaDB",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog=__doc__,
    )
    subparsers = parser.add_subparsers(dest="command", required=True)

    # --- ingest ---
    ingest_parser = subparsers.add_parser("ingest", help="PDFs in Vektordatenbank laden")
    ingest_parser.add_argument("pdfs", nargs="+", type=Path, help="PDF-Dateien")
    ingest_parser.add_argument(
        "--chunking", "-c",
        choices=CHUNKING_METHODS,
        default="recursive",
        help="Chunking-Methode (default: recursive)",
    )

    # --- chat ---
    chat_parser = subparsers.add_parser("chat", help="Interaktiven Chat starten")
    chat_parser.add_argument("pdfs", nargs="+", type=Path, help="PDF-Dateien (müssen bereits ingested sein)")
    chat_parser.add_argument(
        "--chunking", "-c",
        choices=CHUNKING_METHODS,
        default="recursive",
        help="Chunking-Methode (muss zum Ingest passen, default: recursive)",
    )
    chat_parser.add_argument(
        "--top-k", "-k",
        type=int,
        default=4,
        help="Anzahl der Kontext-Chunks pro Anfrage (default: 4)",
    )
    chat_parser.add_argument(
        "--model", "-m",
        default="llama3.2:3b",
        help="Ollama-Modell (default: llama3.2:3b)",
    )

    return parser.parse_args()


def main() -> None:
    args = parse_args()

    if args.command == "ingest":
        from rag.ingest import ingest
        ingest(args.pdfs, args.chunking)

    elif args.command == "chat":
        from rag.chat import chat
        chat(args.pdfs, args.chunking, top_k=args.top_k, llm_model=args.model)


if __name__ == "__main__":
    main()
