"""
Chunking Methode 1: Fixed-Size Chunking
Einfachste Methode – gleichmäßige Blöcke fixer Zeichenlänge mit Overlap.
Ignoriert Satzgrenzen. Gut als Baseline.
"""
from langchain_text_splitters import CharacterTextSplitter
from langchain_core.documents import Document


def chunk(docs: list[Document], chunk_size: int = 500, chunk_overlap: int = 50) -> list[Document]:
    splitter = CharacterTextSplitter(
        separator="",
        chunk_size=chunk_size,
        chunk_overlap=chunk_overlap,
        length_function=len,
    )
    chunks = splitter.split_documents(docs)
    for i, chunk in enumerate(chunks):
        chunk.metadata["chunk_index"] = i
        chunk.metadata["chunking_method"] = "fixed_size"
    return chunks
