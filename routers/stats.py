
from fastapi import APIRouter

from dependencies import StoreDep
from docs import stats
from models import Stats

router = APIRouter(prefix="/stats", tags=["stats"])

@router.get("")
async def get_stats(store: StoreDep) -> Stats:
    documents = store.all()    
    return stats(documents)
         
