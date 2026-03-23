import streamlit as st
from graph.workflow import build_graph
from config import NEWS_URLS
import os

st.set_page_config(
    page_title="Research Intel Bot",
    page_icon="🤖",
    layout="wide"
)

st.title("🤖 Research Intelligence System")
st.caption("Your AI-powered assistant for the latest news across defense, tech, science and space.")

# Sidebars
with st.sidebar:
    st.header("Data Sources")
    st.markdown("**Monitoring URLs:**")
    for url in NEWS_URLS:
        st.caption(url)

    st.divider()
    st.markdown("**Upload Research PDFs:**")
    uploaded = st.file_uploader(
        "Drop PDF here",
        type="pdf",
        accept_multiple_files=True
    )
    if uploaded:
        os.makedirs("./data/pdfs", exist_ok=True)
        for f in uploaded:
            with open(f"./data/pdfs/{f.name}", "wb") as out:
                out.write(f.getbuffer())
        st.success(f"Uploaded {len(uploaded)} PDF(s)")

    st.divider()
    if st.button("Refresh Knowledge Base", type="primary"):
        with st.spinner("Gathering and indexing..."):
            graph = build_graph()
            graph.invoke({
                "urls": NEWS_URLS,
                "raw_docs": [],
                "db_updated": False,
                "user_query": "",
                "final_response": "",
                "sources": [],
                "mode": "ingest"
            })
        st.success("Knowledge base updated!")

# Chat interface
if "messages" not in st.session_state:
    st.session_state.messages = []

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

if prompt := st.chat_input("Ask about defense research..."):
    st.session_state.messages.append({
        "role": "user",
        "content": prompt
    })
    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            graph = build_graph()
            result = graph.invoke({
                "urls": [],
                "raw_docs": [],
                "db_updated": False,
                "user_query": prompt,
                "final_response": "",
                "sources": [],
                "mode": "chat"
            })
            response = result["final_response"]
            st.markdown(response)

    st.session_state.messages.append({
        "role": "assistant",
        "content": response
    })
