import time
from typing import Annotated

from fastapi import APIRouter, HTTPException, Query
from pydantic import BaseModel, Field

from dependencies import StoreDep
from docs import chunk_document
from models import Document
from processing import summarize_all
from schemas import DocumentDetail, DocumentSummary, SummarizeRequest, SummarizeResponse

router = APIRouter(prefix="/documents", tags=["documents"])

class DocumentFilters(BaseModel):
    tag: str | None = None
    limit: int = Field(default=20, ge=1, le=100)



@router.get("")
async def list_documents(filters: Annotated[DocumentFilters, Query()], store: StoreDep) -> list[DocumentSummary]:
    documents = store.list_documents(tag=filters.tag)
    
    return [
        DocumentSummary(id=doc_id, **doc.model_dump())
        for doc_id, doc in documents[: filters.limit]
    ]    

@router.get("/{doc_id}")
async def get_document(doc_id: int, store: StoreDep) -> DocumentDetail:
    document = store.get(doc_id)

    if document is None:
        raise HTTPException(status_code=404, detail="Documento no encontrado")

    return DocumentDetail(
        id=doc_id,
        word_count=len(document.content.split()),
        **document.model_dump(),
    )

@router.post("", status_code=201)
async def create_document(doc: Document, store: StoreDep) -> DocumentDetail:
    doc_id = store.add(doc)

    return DocumentDetail(
        id=doc_id,
        word_count=len(doc.content.split()),
        **doc.model_dump(),
    )

@router.post("/{doc_id}/summarize")
async def summarize_document(doc_id:int, params: SummarizeRequest, store: StoreDep) -> SummarizeResponse:
    document = store.get(doc_id)

    if document is None:
        raise HTTPException(status_code=404, detail="Documento no encontrado")
    
    chunks = list(chunk_document(document, params.size, params.overlap))
    
    inicio = time.perf_counter()
    summarize = await summarize_all(chunks, params.max_concurrent)    
    elapsed = time.perf_counter() - inicio


 
    return SummarizeResponse( 
        doc_title=document.title,
        chunk_count=len(chunks),
        summaries=summarize,
        elapsed_seconds=round(elapsed, 3),
    )
