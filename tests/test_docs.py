import json

import pytest
from pydantic import ValidationError

from docs import chunk, chunk_document, group_by_tag, load_docs, stats
from models import Chunk, Document, Stats


class TestLoadDocs:
    def test_load_docs_from_file(self, tmp_path):
        data = [
            {
                "title": "Test Doc",
                "content": "Contenido suficiente para pasar la validacion minima del campo",
                "tags": ["test"],
                "year": 2024,
            }
        ]
        file = tmp_path / "docs.json"
        file.write_text(json.dumps(data), encoding="utf-8")
        result = load_docs(str(file))
        assert len(result) == 1
        assert isinstance(result[0], Document)
        assert result[0].title == "Test Doc"

    def test_load_docs_empty_list(self, tmp_path):
        file = tmp_path / "empty.json"
        file.write_text("[]", encoding="utf-8")
        result = load_docs(str(file))
        assert result == []

    def test_load_docs_invalid_document(self, tmp_path):
        file = tmp_path / "badDocument.json"
        file.write_text('[{"title": "", "content": "contenido suficiente para validar"}]', encoding="utf-8")
        with pytest.raises(ValidationError):
            load_docs(str(file))

    def test_load_docs_invalid_json(self, tmp_path):
        file = tmp_path / "badJson.json"
        file.write_text('not json', encoding="utf-8")
        with pytest.raises(ValidationError):
            load_docs(str(file))

    def test_load_docs_file_not_found(self):
        with pytest.raises(FileNotFoundError):
            load_docs("/nonexistent/path.json")


class TestStats:
    def test_stats_calculates_correctly(self, sample_documents):
        result = stats(sample_documents)
        assert isinstance(result, Stats)
        assert result.total_documents == 3
        assert result.total_words > 0
        assert result.average_words > 0
        assert result.longest_document == "Documento Largo"

    def test_stats_single_document(self, sample_document):
        result = stats([sample_document])
        assert result.total_documents == 1
        assert result.longest_document == "Test Document"

    def test_stats_empty_list_raises(self):
        with pytest.raises(ValueError, match="No documents"):
            stats([])


class TestGroupByTag:
    def test_group_by_tag(self, sample_documents):
        result = group_by_tag(sample_documents)
        assert "test" in result
        assert len(result["test"]) == 2
        assert "largo" in result
        assert "Documento Largo" in result["largo"]
        assert "Documento Sin Year" in result["largo"]

    def test_group_by_tag_empty(self):
        result = group_by_tag([])
        assert result == {}

    def test_group_by_tag_no_tags(self):
        doc = Document(
            title="Sin Tags",
            content="Documento sin etiquetas con contenido suficiente para validar",
        )
        result = group_by_tag([doc])
        assert result == {}


class TestChunk:
    def test_basic_chunking(self):
        text = "uno dos tres cuatro cinco seis"
        chunks = list(chunk(text, size=3))
        assert chunks == ["uno dos tres", "cuatro cinco seis"]

    def test_chunking_with_overlap(self):
        text = "uno dos tres cuatro cinco seis"
        chunks = list(chunk(text, size=3, overlap=1))
        assert chunks[0] == "uno dos tres"
        assert chunks[1] == "tres cuatro cinco"
        assert chunks[2] == "cinco seis"

    def test_chunk_size_larger_than_text(self):
        text = "uno dos tres"
        chunks = list(chunk(text, size=10))
        assert chunks == ["uno dos tres"]

    def test_chunk_size_zero_raises(self):
        with pytest.raises(ValueError, match="Chunk size must be greater than 0"):
            list(chunk("texto", size=0))

    def test_chunk_negative_size_raises(self):
        with pytest.raises(ValueError, match="Chunk size must be greater than 0"):
            list(chunk("texto", size=-1))

    def test_chunk_overlap_equals_size_raises(self):
        with pytest.raises(ValueError, match="Overlap must be a non-negative"):
            list(chunk("texto", size=3, overlap=3))

    def test_chunk_negative_overlap_raises(self):
        with pytest.raises(ValueError, match="Overlap must be a non-negative"):
            list(chunk("texto", size=3, overlap=-1))

    def test_chunk_empty_text(self):
        chunks = list(chunk("", size=3))
        assert chunks == []


class TestChunkDocument:
    def test_chunk_document_produces_chunks(self, sample_document):
        chunks = list(chunk_document(sample_document, size=5, overlap=0))
        assert len(chunks) > 0
        assert all(isinstance(c, Chunk) for c in chunks)
        assert all(c.doc_title == "Test Document" for c in chunks)

    def test_chunk_document_indices_sequential(self, sample_document):
        chunks = list(chunk_document(sample_document, size=5, overlap=0))
        for i, c in enumerate(chunks):
            assert c.index == i

    def test_chunk_document_word_count_matches(self, sample_document):
        chunks = list(chunk_document(sample_document, size=5, overlap=0))
        for c in chunks:
            assert c.word_count == len(c.text.split())

    def test_chunk_document_with_overlap(self, sample_document):
        chunks = list(chunk_document(sample_document, size=5, overlap=2))
        assert len(chunks) > 1
