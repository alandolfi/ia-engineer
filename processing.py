import asyncio
import random

from models import Chunk


async def fake_summarize(chunk: Chunk) -> str:
    await asyncio.sleep(random.uniform(0.1, 0.5))  # Simulate network delay
    return f"Resumen de '{chunk.doc_title}' #{chunk.index}: {" ".join(chunk.text.split()[:5])}..."

async def summarize_all(chunks: list[Chunk], max_concurrent: int = 5) -> list[str]:
    semaphore = asyncio.Semaphore(max_concurrent)

    async def sem_summarize(chunk: Chunk) -> str:
        async with semaphore:
            return await fake_summarize(chunk)

    tasks = [sem_summarize(chunk) for chunk in chunks]
    return await asyncio.gather(*tasks)