from langgraph.graph import (
    StateGraph,
    END
)

from backend.agents.state import AgentState

from backend.agents.nodes import (
    planner_node,
    retrieval_node,
    web_search_node,
    generation_node
)


# Create workflow
workflow = StateGraph(AgentState)


# Add nodes
workflow.add_node(
    "planner",
    planner_node
)

workflow.add_node(
    "retrieve",
    retrieval_node
)

workflow.add_node(
    "web_search",
    web_search_node
)

workflow.add_node(
    "generate",
    generation_node
)


# Entry point
workflow.set_entry_point("planner")


# Routing function
def route_decision(state):

    return state["route"]


# Conditional routing
workflow.add_conditional_edges(

    "planner",

    route_decision,

    {
        "retrieval": "retrieve",

        "web": "web_search",

        "direct": "generate"
    }
)


# Workflow edges

workflow.add_edge(
    "retrieve",
    "generate"
)

workflow.add_edge(
    "web_search",
    "generate"
)


# End workflow
workflow.add_edge(
    "generate",
    END
)


# Compile graph
graph = workflow.compile()