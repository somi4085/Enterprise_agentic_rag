from agents.tools import retrieval_tool

from backend.generation.generator import generate_response

from backend.app.web_search import search_web


def planner_node(state):

    query = state["query"].lower()

    if "latest" in query or "today" in query:

        state["route"] = "web"

    else:

        state["route"] = "retrieval"

    return state


def retrieval_node(state):

    query = state["query"]

    docs = retrieval_tool(query)

    state["retrieved_docs"] = docs

    return state



def generation_node(state):

    query = state["query"]

    docs = state["retrieved_docs"]

    web_results = state["web_results"]

    response = generate_response(

        query,

        docs,

        web_results,

        session_id="agent_session"
    )

    state["response"] = response

    return state
def web_search_node(state):

    query = state["query"]

    results = search_web(query)

    state["web_results"] = results

    return state