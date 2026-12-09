import pytest

from models import Document


@pytest.fixture
def sample_document():
    return Document(
        title="Test Document",
        content="Este es un documento de prueba con suficientes palabras para pasar la validacion minima",
        tags=["test", "example"],
        year=2024,
    )


@pytest.fixture
def sample_documents():
    return [
        Document(
            title="Documento Corto",
            content="Este es un documento corto con pocas palabras pero suficientes para validar",
            tags=["corto", "test"],
            year=2020,
        ),
        Document(
            title="Documento Largo",
            content="Este es un documento mucho mas largo que contiene muchas mas palabras para poder verificar que la funcion de estadisticas funciona correctamente y detecta el documento mas largo",
            tags=["largo", "test"],
            year=2021,
        ),
        Document(
            title="Documento Sin Year",
            content="Este documento no tiene year definido pero si tiene tags y contenido suficiente",
            tags=["largo", "otro"],
        ),
    ]
