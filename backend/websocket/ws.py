from fastapi import APIRouter
from fastapi import WebSocket

from backend.retrieval.query_processor import ask_stream

router = APIRouter()


@router.websocket("/ws")

async def websocket_endpoint(
    websocket: WebSocket
):

    await websocket.accept()

    while True:

        query = await websocket.receive_text()

        stream = ask_stream(

            query=query,

            session_id="streamlit_user"
        )

        for token in stream:

            await websocket.send_text(token)