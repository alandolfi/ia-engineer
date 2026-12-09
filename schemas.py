from typing import Self

from pydantic import BaseModel, Field, model_validator


class DocumentSummary(BaseModel):
    id: int
    title: str
    tags: list[str]
    year: int | None = None


class DocumentDetail(BaseModel):
    id: int
    title: str
    tags: list[str]
    year: int | None = None
    content: str
    word_count: int

class SummarizeRequest(BaseModel):
    size: int = Field(default=30, ge=5, le=500)
    overlap: int = Field(default=5, ge=0)
    max_concurrent: int = Field(default=5, ge=1, le=20)

    @model_validator(mode="after")
    def overlap_menor_que_size(self) -> Self:
        if self.overlap >= self.size:
            raise ValueError("overlap debe ser menor que size")
        return self
class SummarizeResponse(BaseModel):
    doc_title: str
    chunk_count: int
    summaries: list[str]
    elapsed_seconds: float
