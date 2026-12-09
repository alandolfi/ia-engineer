from pydantic import Field, field_validator, BaseModel


class Document(BaseModel):
    id: int | None = None
    title: str = Field(max_length=200, min_length=1)
    content: str = Field(min_length=20)
    tags: list[str] = Field(default_factory=list)
    year: int | None = Field(default=None, ge=1000, le=2100)

    @field_validator("tags")
    @classmethod
    def normalize_tags(cls, v: list[str]) -> list[str]:
        return list(dict.fromkeys([tag.lower().strip() for tag in v]))

class Stats(BaseModel):
    total_documents: int = 0
    total_words: int = 0
    average_words: float = 0.0
    longest_document: str = ""


class Chunk(BaseModel):
    doc_title: str = Field(max_length=200, min_length=1)
    index: int = Field(ge=0)
    text: str = Field(min_length=1)
    word_count: int = Field(ge=1)