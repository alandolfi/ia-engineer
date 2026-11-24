import json
from pathlib import Path

def load_docs(path) -> list[dict]:
    """
    Load documents from a specified path.

    Args:
        path (str): The file path to load documents from.

    Returns:
        list[dict]: A list of documents, where each document is represented as a dictionary.
    """
    # Placeholder for actual loading logic
    # This function should read the file at 'path' and return a list of document dictionaries
    try:
        with open(Path(path), 'r') as f:
            return json.load(f)
    except (FileNotFoundError):
        print(f"File not found at {path}. Please check the file path.")
        return []   
    except (json.JSONDecodeError):
        print(f"Error decoding JSON from the file at {path}. Please check the file format.")
        return []

def stats(docs: list[dict]) -> dict:
    """
    Calculate statistics from the loaded documents.

    Args:
        docs (list[dict]): A list of documents, where each document is represented as a dictionary.

    Returns:
        dict: A dictionary containing various statistics about the documents.
    """
    total_docs = len(docs)
    total_words = sum(len(doc.get('content', '').split()) for doc in docs)
    avg_words_per_doc = total_words / total_docs if total_docs > 0 else 0

    return {
        'total_documents': total_docs,
        'total_words': total_words,
        'average_words_per_document': avg_words_per_doc
    }

def group_by_tag(docs: list[dict]) -> dict:
    tag_groups = {}
    for doc in docs:
        tags = doc.get('tags', [])
        for tag in tags:
            if tag not in tag_groups:
                tag_groups[tag] = []
            tag_groups[tag].append(doc.get('title', 'Sin title'))
    return tag_groups

def chunk(text: str, size:int, overlap:int=0) -> list[str]:
    """
    Split a text into chunks of a specified size with optional overlap.

    Args:
        text (str): The text to be chunked.
        size (int): The size of each chunk.
        overlap (int, optional): The number of overlapping characters between chunks. Defaults to 0.

    Returns:
        list[str]: A list of text chunks.
    """
    if size <= 0:
        raise ValueError("Chunk size must be greater than 0.")
    if overlap < 0:
        raise ValueError("Overlap must be non-negative.")
    
    chunks = []
    start = 0
    while start < len(text):
        end = start + size
        chunks.append(text[start:end])
        start += size - overlap
    return chunks

if __name__ == "__main__":
    # Example usage
    path = "./doc.json"  # Replace with the actual path to your documents
    documents = load_docs(path)
    
    # Calculate statistics
    document_stats = stats(documents)
    print("Document Statistics:", document_stats)
    
    # Group documents by tags
    # grouped_docs = group_by_tag(documents)
    # print("Grouped Documents by Tag:", grouped_docs)
    
    # Example of chunking a text
    largo = max(documents,key=lambda x: len(x.get('content', ''))).get('content', '')
    # text_chunks = chunk(largo, size=10, overlap=2)
    text_chunks = chunk(largo, size=15, overlap=5)
    
    print("Text Chunks:", text_chunks)
