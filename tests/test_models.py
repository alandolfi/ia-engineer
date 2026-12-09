import pytest
from pydantic import ValidationError

from models import Chunk, Document, Stats


class TestDocument:
    def test_valid_document(self, sample_document):
        assert sample_document.title == "Test Document"
        assert sample_document.year == 2024
        assert sample_document.tags == ["test", "example"]

    def test_tags_normalized_to_lowercase(self):
        doc = Document(
            title="Test",
            content="Contenido suficiente para pasar la validacion minima del campo",
            tags=["Python", "  Django  ", "FLASK"],
        )
        assert doc.tags == ["python", "django", "flask"]

    def test_duplicate_tags_removed(self):
        doc = Document(
            title="Test",
            content="Contenido suficiente para pasar la validacion minima del campo",
            tags=["python", "Python", "PYTHON"],
        )
        assert doc.tags == ["python"]

    def test_default_tags_empty(self):
        doc = Document(
            title="Test",
            content="Contenido suficiente para pasar la validacion minima del campo",
        )
        assert doc.tags == []

    def test_default_year_none(self):
        doc = Document(
            title="Test",
            content="Contenido suficiente para pasar la validacion minima del campo",
        )
        assert doc.year is None

    def test_title_too_short(self):
        with pytest.raises(ValidationError):
            Document(
                title="",
                content="Contenido suficiente para pasar la validacion minima del campo",
            )

    def test_title_too_long(self):
        with pytest.raises(ValidationError):
            Document(
                title="a" * 201,
                content="Contenido suficiente para pasar la validacion minima del campo",
            )

    def test_content_too_short(self):
        with pytest.raises(ValidationError):
            Document(title="Test", content="Corto")

    def test_year_too_low(self):
        with pytest.raises(ValidationError):
            Document(
                title="Test",
                content="Contenido suficiente para pasar la validacion minima del campo",
                year=999,
            )

    def test_year_too_high(self):
        with pytest.raises(ValidationError):
            Document(
                title="Test",
                content="Contenido suficiente para pasar la validacion minima del campo",
                year=2101,
            )


class TestStats:
    def test_default_values(self):
        s = Stats()
        assert s.total_documents == 0
        assert s.total_words == 0
        assert s.average_words == 0.0
        assert s.longest_document == ""


class TestChunk:
    def test_valid_chunk(self):
        c = Chunk(doc_title="Doc", index=0, text="hello world", word_count=2)
        assert c.doc_title == "Doc"
        assert c.index == 0
        assert c.word_count == 2

    def test_negative_index(self):
        with pytest.raises(ValidationError):
            Chunk(doc_title="Doc", index=-1, text="hello", word_count=1)

    def test_zero_word_count(self):
        with pytest.raises(ValidationError):
            Chunk(doc_title="Doc", index=0, text="hello", word_count=0)

    def test_empty_text(self):
        with pytest.raises(ValidationError):
            Chunk(doc_title="Doc", index=0, text="", word_count=1)

    def test_empty_doc_title(self):
        with pytest.raises(ValidationError):
            Chunk(doc_title="", index=0, text="hello", word_count=1)
