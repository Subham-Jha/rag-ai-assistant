# rag-ai-assistant

# RAG AI Assistant

A conversational AI assistant built using Retrieval-Augmented Generation (RAG), LangChain, ChromaDB, HuggingFace embeddings, Ollama, and Streamlit.

## Features

* Conversational AI chatbot
* Retrieval-Augmented Generation (RAG)
* Semantic document search
* Conversational memory
* Query rewriting for better retrieval
* Local LLM support using Ollama + Llama3
* Streamlit web interface
* Chroma vector database integration

---

# Technologies Used

* Python
* LangChain
* ChromaDB
* HuggingFace Embeddings
* Ollama
* Llama3
* Streamlit

---

# Project Structure

```bash
RAG_Project/
│
├── app.py
├── history_aware_generation.py
├── ingestion_pipeline.py
├── retrieval_pipeline.py
├── docs/
├── db/
├── README.md
├── .gitignore
```

---

# How It Works

1. Documents are loaded from the `docs/` folder
2. Documents are chunked into smaller pieces
3. Embeddings are created using HuggingFace models
4. Embeddings are stored in ChromaDB
5. User query is converted into embeddings
6. Relevant document chunks are retrieved
7. Llama3 generates final response using retrieved context

---

# Setup Instructions

## 1. Clone Repository

```bash
git clone https://github.com/Subham-Jha/rag-ai-assistant.git
```

## 2. Open Project

```bash
cd rag-ai-assistant
```

## 3. Create Virtual Environment

```bash
python -m venv venv
```

## 4. Activate Virtual Environment

### Windows

```bash
venv\Scripts\activate
```

### Mac/Linux

```bash
source venv/bin/activate
```

---

# Install Dependencies

```bash
pip install -r requirements.txt
```

---

# Run Ollama

Make sure Ollama is installed and llama3 model is downloaded.

```bash
ollama run llama3
```

---

# Run Streamlit App

```bash
streamlit run app.py
```

---

# Future Improvements

* PDF Upload Support
* Voice Assistant Integration
* Persistent Memory
* Web Search
* Better UI/UX
* Multi-Agent Support

---

# Author

Subham Jha
