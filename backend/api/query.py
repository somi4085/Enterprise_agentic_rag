from fastapi import APIRouter
from pydantic import BaseModel

from retrieval.query_processor import ask_stream,ask
from fastapi.responses import StreamingResponse

router = APIRouter()


class QueryRequest(BaseModel):

    query: str
    session_id: str


@router.post("/query")

async def query_rag(request: QueryRequest):

    result = ask(
        request.query,
        request.session_id
    )

    return result

@router.post("/stream")

async def stream_rag(request: QueryRequest):

    result = ask_stream(
        request.query,
        request.session_id
    )

    return StreamingResponse(
        result,
        media_type="text/plain"
    )