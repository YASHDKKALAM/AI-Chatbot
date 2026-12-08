# Basic RAG Application – Python + Ollama

A beginner-friendly Retrieval-Augmented Generation (RAG) application built from scratch using Python, Ollama, and ChromaDB.

This project demonstrates how to build a document-based AI assistant that retrieves relevant information from custom documents and uses an LLM to generate answers.

## Tech Stack

- **Python** – Application development
- **Ollama (Llama 3.2)** – Local LLM for answer generation
- **Ollama (nomic-embed-text)** – Text embedding generation
- **ChromaDB** – Vector database for storing and searching embeddings
- **NumPy** – Numerical operations

## RAG Architecture

1. **Document Loading:** Read text documents.
2. **Text Chunking:** Split documents into smaller chunks using chunk size and overlap.
3. **Embedding Generation:** Convert text chunks into numerical vectors using `nomic-embed-text`.
4. **Vector Storage:** Store chunks, embeddings, IDs, and metadata in ChromaDB.
5. **Similarity Search:** Convert user questions into embeddings and retrieve relevant chunks.
6. **Context Retrieval:** Prepare the retrieved information as context.
7. **LLM Integration:** Send the question and context to Llama 3.2.
8. **Answer Generation:** Generate answers grounded in the retrieved documents.

## Project Structure

```text
Basic-RAG/
│
├── documents/
│   └── company_policy.txt
│
├── chroma_db/
│
├── document_loader.py
├── text_chunker.py
├── embedding.py
├── vector_store.py
├── retriever.py
├── rag_pipeline.py
│
└── README.md
```

## Setup

### 1. Install Ollama models

```bash
ollama pull llama3.2
ollama pull nomic-embed-text
```

### 2. Create Python environment

```bash
python -m venv venv
venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install ollama chromadb numpy
```

### 4. Run the application

```bash
python rag_pipeline.py
```

Ask questions about the documents in the `documents` folder.

Type `exit` to quit.

## Key Concepts Learned

- Understanding RAG architecture
- Document loading and text extraction
- Chunk size and chunk overlap
- Text embeddings and vector dimensions
- Vector database and persistent storage
- Semantic similarity search
- Query embedding generation
- Context construction and prompt engineering
- Connecting a local LLM with retrieved document context
- Basic hallucination reduction through context-based prompting

## Learning Outcome

Successfully implemented a basic RAG pipeline from scratch without using LangChain or LangGraph.

The application can retrieve relevant document information and generate context-based answers using a locally running LLM.

**Next Learning Goals:** Advanced RAG, hybrid search, reranking, LangChain, LangGraph, and Agentic RAG.
