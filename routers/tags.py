from typing import Annotated

from fastapi import APIRouter, Query


from dependencies import StoreDep
from models import Stats, Document
from docs import stats


router = APIRouter(prefix="/tags", tags=["tags"])

@router.get("/")
async def get_tags(store: StoreDep) -> list[str]:
    documents = store.all()    
    tags = set()
    for doc in documents:
        tags.update(doc.tags)

    return sorted(tags)
         
