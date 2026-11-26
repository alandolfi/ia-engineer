import json
from pathlib import Path
from collections.abc import Iterator
from collections import defaultdict


def load_docs(path) -> list[dict]:
    return json.loads(Path(path).read_text(encoding="utf-8"))


def stats(docs: list[dict]) -> dict:
    total_docs = len(docs)
    total_words = sum(len(doc.get("content", "").split()) for doc in docs)
    avg_words_per_doc = round(total_words / total_docs if total_docs > 0 else 0, 1)
    longest_doc = max(docs, key=lambda d: len(d.get("content").split()))["title"]

    return {
        "total_documents": total_docs,
        "total_words": total_words,
        "average_words_per_document": avg_words_per_doc,
        "longest_document": longest_doc,
    }


def group_by_tag(docs: list[dict]) -> dict[str, list[dict]]:
    tag_groups: dict[str, list[dict]] = defaultdict(list)
    for doc in docs:
        for tag in doc.get("tags", []):
            tag_groups[tag].append(doc["title"])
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


if __name__ == "__main__":
    # Example usage
    path = "./doc.json"  # Replace with the actual path to your documents
    documents = load_docs(path)

    # Calculate statistics
    document_stats = stats(documents)
    print("Document Statistics:", document_stats)

    # Group documents by tags
    grouped_docs = group_by_tag(documents)
    print("Grouped Documents by Tag:", grouped_docs)

    # Example of chunking a text
    largo = max(documents, key=lambda x: len(x.get("content", ""))).get("content", "")
    # text_chunks = chunk(largo, size=10, overlap=2)
    text_chunks = chunk(largo, size=6, overlap=3)
    for chunks_text in text_chunks:
        print("Chunk:", chunks_text)
