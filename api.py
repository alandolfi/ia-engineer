from fastapi import FastAPI
from routers.documents import router as documents_router
from routers.tags import router as tags_router
from routers.stats import router as stats_router
from store import DocumentStore
from docs import load_docs
from contextlib import asynccontextmanager

@asynccontextmanager
async def lifespan(app: FastAPI):
    app.state.store = DocumentStore(load_docs("doc.json"))
    yield

app = FastAPI(title="AI Eng API", lifespan=lifespan)

app.include_router(documents_router)
app.include_router(tags_router)
app.include_router(stats_router)

@app.get("/health")
async def health():
    return {"status": "ok"}