from __future__ import annotations

from models import Document
from docs import load_docs


class DocumentStore:
    def __init__(self, docs: List[Document]):   
        self._docs: dict[int, Document] = {}
        for i, doc in enumerate(docs, start=1):
            self._docs[i] = doc
        self._next_id = len(docs) + 1

    def list(self, tag: str | None = None) -> list[tuple[int, Document]]:
        if tag:
            return [
                (doc_id, doc)
                for doc_id, doc in self._docs.items()
                if tag is None or tag in doc.tags
            ]
        return [(i, doc) for i, doc in enumerate(self._docs)]

    def get(self, doc_id: int) -> Document | None:
        if 0 <= doc_id < len(self._docs):
            return self._docs[doc_id]
        return None

    def add(self, document: Document):
        doc_id = self._next_id
        self._docs[doc_id] = document
        self._next_id += 1
        return doc_id   

    def all(self) -> list[Document]:
        return list(self._docs.values())