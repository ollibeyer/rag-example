"""
Chunking Methode 2: Recursive Character Splitting
Hierarchisches Splitting nach Separator-Priorität: Absatz → Zeile → Satz → Wort.
State-of-the-art für allgemeine Texte – respektiert natürliche Textgrenzen.
"""
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_core.documents import Document


def chunk(docs: list[Document], chunk_size: int = 500, chunk_overlap: int = 50) -> list[Document]:
    splitter = RecursiveCharacterTextSplitter(
        separators=["\n\n", "\n", ". ", "! ", "? ", " ", ""],
        chunk_size=chunk_size,
        chunk_overlap=chunk_overlap,
        length_function=len,
    )
    chunks = splitter.split_documents(docs)
    for i, chunk in enumerate(chunks):
        chunk.metadata["chunk_index"] = i
        chunk.metadata["chunking_method"] = "recursive"
    return chunks
