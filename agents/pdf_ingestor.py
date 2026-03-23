import os
from langchain_community.document_loaders import PyPDFLoader
from config import PDF_FOLDER


def pdf_ingestor_agent(state: dict) -> dict:
    pdf_docs = []

    if not os.path.exists(PDF_FOLDER):
        os.makedirs(PDF_FOLDER)
        return state

    for filename in os.listdir(PDF_FOLDER):
        if filename.endswith(".pdf"):
            path = os.path.join(PDF_FOLDER, filename)
            try:
                loader = PyPDFLoader(path)
                pages = loader.load()
                for page in pages:
                    pdf_docs.append({
                        "source": filename,
                        "content": page.page_content,
                        "type": "pdf"
                    })
                print(f"[PDF Ingestor] Loaded: {filename}")
            except Exception as e:
                print(f"[PDF Ingestor] Error on {filename}: {e}")

    state["raw_docs"] = state.get("raw_docs", []) + pdf_docs
    return state
