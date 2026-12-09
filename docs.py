from collections import defaultdict
from collections.abc import Iterator
from pathlib import Path

from pydantic import TypeAdapter

from models import Chunk, Document, Stats

_docs_adapter = TypeAdapter(list[Document])

def load_docs(path) -> list[Document]:    
    return _docs_adapter.validate_json(Path(path).read_text(encoding="utf-8"))


def stats(docs: list[Document]) -> Stats:

    if not docs:
        raise ValueError("No documents to calculate statistics")

    total_docs = len(docs)
    total_words = sum(len(doc.content.split()) for doc in docs)
    avg_words_per_doc = round(total_words / total_docs if total_docs > 0 else 0, 1)
    longest_doc = max(docs, key=lambda d: len(d.content.split())).title

    return Stats(
        total_documents=total_docs,
        total_words=total_words,
        average_words=avg_words_per_doc,
        longest_document=longest_doc
    )           


def group_by_tag(docs: list[Document]) -> dict[str, list[str]]:
    tag_groups: dict[str, list[str]] = defaultdict(list)
    for doc in docs:
        for tag in doc.tags:
            tag_groups[tag].append(doc.title)
    return dict(tag_groups)


def chunk(text: str, size: int, overlap: int = 0) -> Iterator[str]:
    if size <= 0:
        raise ValueError("Chunk size must be greater than 0.")
    if not 0 <= overlap < size:
        raise ValueError(
            "Overlap must be a non-negative integer less than the chunk size."
        )

    words = text.split()
    step = size - overlap
    for start in range(0, len(words), step):
        yield " ".join(words[start : start + size])
        if start + size >= len(words):
            break

def chunk_document (doc: Document, size: int, overlap: int = 0) -> Iterator[Chunk]:
    for index, chunk_text in enumerate(chunk(doc.content, size, overlap)):
        yield Chunk(
            doc_title=doc.title,
            index=index,
            text=chunk_text,
            word_count=len(chunk_text.split())
        )
    
