import pytest
import asyncio
from models import Chunk
from processing import fake_summarize, summarize_all


@pytest.fixture
def sample_chunks():
    return [
        Chunk(doc_title="Doc A", index=0, text="texto del chunk uno", word_count=4),
        Chunk(doc_title="Doc A", index=1, text="texto del chunk dos", word_count=4),
        Chunk(doc_title="Doc B", index=1, text="otro texto diferente aqui mas largo para probar el limite de concurrencia", word_count=12),
    ]


class TestFakeSummarize:
    @pytest.mark.asyncio
    async def test_returns_summary_string(self):
        c = Chunk(doc_title="Mi Doc", index=2, text="hola mundo", word_count=2)
        result = await fake_summarize(c)
        assert "Mi Doc" in result
        assert "#2" in result
        assert "hola mundo" in result


class TestSummarizeAll:
    @pytest.mark.asyncio
    async def test_summarize_all_returns_list(self, sample_chunks):
        results = await summarize_all(sample_chunks, max_concurrent=2)
        assert len(results) == 3
        assert all(isinstance(r, str) for r in results)

    @pytest.mark.asyncio
    async def test_summarize_all_empty(self):
        results = await summarize_all([], max_concurrent=5)
        assert results == []

    @pytest.mark.asyncio
    async def test_summarize_all_respects_concurrency(self, sample_chunks):
        results = await summarize_all(sample_chunks, max_concurrent=1)
        assert len(results) == 3
    
    @pytest.mark.asyncio
    async def test_summarize_all_respects_concurrency_5_words(self, sample_chunks):
        # armo el test para el caso que retorne 5 palabras por chunk pero solo para el chunk que tiene mas palabras
        results = await summarize_all(sample_chunks, max_concurrent=2)    
        resumen = results[2].split(": ", 1)[1].removesuffix("...")
        assert len(results) == 3
        assert len(resumen.split()) == 5




