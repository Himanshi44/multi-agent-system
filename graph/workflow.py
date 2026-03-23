from langgraph.graph import StateGraph, END
from agents.gatherer import gatherer_agent
from agents.pdf_ingestor import pdf_ingestor_agent
from agents.updater import updater_agent
from agents.rag_agent import rag_chatbot_agent
from typing import TypedDict, List


class AgentState(TypedDict):
    urls: List[str]
    raw_docs: List[dict]
    db_updated: bool
    user_query: str
    final_response: str
    sources: List[str]
    mode: str


def route_after_update(state: AgentState) -> str:
    if state.get("user_query"):
        return "chat"
    return "end"


def build_graph():
    graph = StateGraph(AgentState)

    graph.add_node("gather",     gatherer_agent)
    graph.add_node("ingest_pdf", pdf_ingestor_agent)
    graph.add_node("update",     updater_agent)
    graph.add_node("chat",       rag_chatbot_agent)

    graph.set_entry_point("gather")
    graph.add_edge("gather",     "ingest_pdf")
    graph.add_edge("ingest_pdf", "update")

    graph.add_conditional_edges(
        "update",
        route_after_update,
        {"chat": "chat", "end": END}
    )

    graph.add_edge("chat", END)

    return graph.compile()
