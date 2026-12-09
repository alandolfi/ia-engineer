import asyncio
import time

from docs import chunk_document, group_by_tag, load_docs, stats
from models import Chunk
from processing import summarize_all


async def main():
    # Example usage
    path = "./doc.json"  # Replace with the actual path to your documents
    documents = load_docs(path)

    # Calculate statistics
    document_stats = stats(documents)
    print("Document Statistics:", document_stats)

    # Group documents by tags
    grouped_docs = group_by_tag(documents)
    print("Grouped Documents by Tag:", grouped_docs)

    # Chunks all documents with size: 30 and overlap: 5 and results in a list of chunks
    list_of_chunks: list[Chunk] = []
    start_chunks_read_time = time.perf_counter()
    print("Chunking documents...", start_chunks_read_time)
    for doc in documents:
        list_of_chunks.extend(chunk_document(doc, size=30, overlap=5))
    end_chunks_read_time = time.perf_counter()
    print(f"Chunking completed in {end_chunks_read_time - start_chunks_read_time:.4f} seconds")  

    start_summarization_time = time.perf_counter()
    print("Summarizing chunks...", start_summarization_time)
    summarized_chunks = await summarize_all(list_of_chunks, max_concurrent=5)       
    end_summarization_time = time.perf_counter()
    print("Summarized Chunks:", summarized_chunks)
    print(f"Summarization completed in {end_summarization_time - start_summarization_time:.4f} seconds")

if __name__ == "__main__":
    asyncio.run(main())