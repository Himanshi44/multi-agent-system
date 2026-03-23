# 🛡️ Multi-Agent Research Intelligence System

A multi-agent AI chatbot system built with **LangChain** and **LangGraph** that continuously monitors live news websites and research PDFs, stores knowledge in a vector database, and answers questions with cited, grounded responses.

---

## 🤖 What It Does

- Automatically scrapes live news from defense, tech, and science websites
- Reads and indexes uploaded PDF research documents
- Stores all knowledge in a local ChromaDB vector database
- Answers user questions using RAG (Retrieval-Augmented Generation)
- Runs as a browser-based chat interface powered by Streamlit

## ⚡ Quick Start

### 1. Clone the repository
```bash
git clone https://github.com/Himanshi44/multi-agent-system.git
cd multi-agent-system
```

### 2. Create and activate virtual environment
```bash
python -m venv venv

# Windows
venv\Scripts\activate

# Mac/Linux
source venv/bin/activate
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Set up API key
Create a `.env` file in the root folder:
```
GROQ_API_KEY=your_groq_api_key_here
```
Get your free API key at [console.groq.com](https://console.groq.com)

### 5. Run the app
```bash
streamlit run app.py
```

Open your browser at `http://localhost:8501`

---

## 💬 How to Use

1. Click **Refresh Knowledge Base** in the sidebar to scrape latest news
2. Optionally upload PDF research documents from the sidebar
3. Type your question in the chat box
4. Get a grounded, cited answer instantly

---

## 📦 Dependencies

```
langchain
langchain-community
langchain-groq
langchain-huggingface
langchain-text-splitters
langchain-core
langgraph
chromadb
sentence-transformers
requests
beautifulsoup4
pypdf
streamlit
python-dotenv
```

