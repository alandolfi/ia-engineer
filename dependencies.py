from typing import Annotated

from fastapi import Depends, Request

from store import DocumentStore


def get_store(request: Request) -> DocumentStore:
    return request.app.state.store

StoreDep = Annotated[DocumentStore, Depends(get_store)]