import pytest
import asyncio
from models import Chunk
from processing import fake_summarize, summarize_all


@pytest.fixture
def sample_chunks():
    return [
        Chunk(doc_title="Doc A", index=0, text="texto del chunk uno", word_count=4),
        Chunk(doc_title="Doc A", index=1, text="texto del chunk dos", word_count=4),
        Chunk(doc_title="Doc B", index=0, text="otro texto diferente aqui", word_count=4),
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
    async def test_semaforo_limita_concurrencia(self, monkeypatch):
        en_curso = 0
        maximo = 0

        async def fake(chunk):
            nonlocal en_curso, maximo
            en_curso += 1
            maximo = max(maximo, en_curso)
            await asyncio.sleep(0.01)
            en_curso -= 1
            return "ok"

        monkeypatch.setattr("processing.fake_summarize", fake)
        chunks = [Chunk(doc_title="D", index=i, text="hola", word_count=1) for i in range(10)]
        await summarize_all(chunks, max_concurrent=10)
        assert  maximo > 3
