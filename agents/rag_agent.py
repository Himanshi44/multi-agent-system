from langchain_groq import ChatGroq
from langchain_core.messages import SystemMessage, HumanMessage
from vectorstore.chroma_store import get_vectorstore
from config import LLM_MODEL, TOP_K_RESULTS
from dotenv import load_dotenv
import os

load_dotenv()

llm = ChatGroq(
    model=LLM_MODEL,
    api_key=os.getenv("GROQ_API_KEY"),
    temperature=0.3
)

def rag_chatbot_agent(state: dict) -> dict:
    query = state.get("user_query", "")

    if not query:
        state["final_response"] = "Please ask a question."
        return state

    vectorstore = get_vectorstore()
    retriever = vectorstore.as_retriever(
        search_kwargs={"k": TOP_K_RESULTS}
    )

    # Retrieve relevant docs
    docs = retriever.invoke(query)
    context = "\n\n".join([doc.page_content for doc in docs])
    sources = list(set([doc.metadata.get("source", "unknown") for doc in docs]))

    # Generate answer using context
    messages = [
        SystemMessage(content=(
            "You are a defense research assistant. "
            "Answer only based on the provided context. "
            "Be factual, concise and professional."
        )),
        HumanMessage(content=(
            f"Context:\n{context}\n\n"
            f"Question: {query}\n\n"
            f"Answer the question based on the context above. "
            f"At the end mention sources: {', '.join(sources)}"
        ))
    ]

    final = llm.invoke(messages)
    state["final_response"] = final.content
    state["sources"] = sources
    return state