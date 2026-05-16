from fastapi import APIRouter
from pydantic import BaseModel

from backend.agents.graph import graph


router = APIRouter()


class AgentRequest(BaseModel):

    query: str


@router.post("/agent")

async def run_agent(request: AgentRequest):

    result = graph.invoke({

        "query": request.query,

        "route": "",

        "retrieved_docs": [],

        "web_results": [],

        "response": "",

        "session_id": "default"
    })

    return result