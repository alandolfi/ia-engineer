from typing import Annotated

from fastapi import APIRouter, Query


from dependencies import StoreDep
from models import Stats, Document
from docs import stats


router = APIRouter(prefix="/stats", tags=["stats"])

@router.get("/")
async def get_tags(store: StoreDep) -> Stats:
    documents = store.all()    
    return stats(documents)
         
