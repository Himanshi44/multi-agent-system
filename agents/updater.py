from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_core.documents import Document
from vectorstore.chroma_store import get_vectorstore
from config import CHUNK_SIZE, CHUNK_OVERLAP


splitter = RecursiveCharacterTextSplitter(
    chunk_size=CHUNK_SIZE,
    chunk_overlap=CHUNK_OVERLAP
)


def updater_agent(state: dict) -> dict:
    raw_docs = state.get("raw_docs", [])

    if not raw_docs:
        print("[Updater] Nothing to update.")
        return state

    vectorstore = get_vectorstore()
    chunks = []

    for doc in raw_docs:
        for chunk in splitter.split_text(doc["content"]):
            chunks.append(Document(
                page_content=chunk,
                metadata={
                    "source": doc["source"],
                    "type": doc.get("type", "unknown")
                }
            ))

    vectorstore.add_documents(chunks)
    print(f"[Updater] Stored {len(chunks)} chunks into ChromaDB.")

    state["raw_docs"] = []
    state["db_updated"] = True
    return state
