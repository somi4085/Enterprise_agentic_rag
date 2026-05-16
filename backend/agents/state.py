from typing import TypedDict, List, Optional, Any


class AgentState(TypedDict):

    # Original user query
    query: str

    # Planner routing decision
    # Example:
    # "retrieval"
    # "web"
    # "both"
    # "direct"
    route: str

    # Retrieved RAG documents
    retrieved_docs: List[Any]

    # Web search outputs
    web_results: List[Any]

    # Final generated response
    response: str

    # Session / memory tracking
    session_id: Optional[str]