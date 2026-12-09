
from fastapi import APIRouter

from dependencies import StoreDep

router = APIRouter(prefix="/tags", tags=["tags"])

@router.get("")
async def get_tags(store: StoreDep) -> list[str]:
    documents = store.all()    
    tags = set()
    for doc in documents:
        tags.update(doc.tags)

    return sorted(tags)
         
