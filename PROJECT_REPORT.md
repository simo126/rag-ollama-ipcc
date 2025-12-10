# RAG IPCC Climate Science - Project Report

**Date:** December 10, 2025  
**Project:** Retrieval-Augmented Generation System for IPCC Climate Reports

---

## Project Overview

Built a local RAG (Retrieval-Augmented Generation) application that enables users to query IPCC AR6 climate reports using natural language questions. The system combines LangChain, Ollama (local LLMs), and ChromaDB to provide accurate, context-based answers derived from official climate science documents.

---

## Technology Stack

- **LLM Framework:** LangChain
- **Local LLM:** Ollama (llama3.1 model)
- **Embeddings:** nomic-embed-text:latest
- **Vector Database:** ChromaDB
- **Backend API:** FastAPI
- **Frontend UI:** Streamlit
- **Document Processing:** PyPDF2, unstructured

---

## System Architecture

![RAG System Architecture](images/arch.png)

The system follows a multi-stage pipeline:

1. **Document Processing:** IPCC PDFs are extracted and chunked
2. **Embeddings Generation:** Text chunks are converted to vector embeddings
3. **Vector Database:** Embeddings stored in ChromaDB for efficient retrieval
4. **RAG Chain:** Combines retrieval and generation for context-aware answers
5. **API Layer:** FastAPI exposes endpoints for querying
6. **Frontend:** Streamlit provides user-friendly interface

---

## Implementation Steps

### 1. Environment Setup

- Installed Python 3.13 and dependencies
- Configured Ollama for local LLM inference
- Pulled required models:
  - `llama3.1:latest` (4.9 GB) - Main language model
  - `nomic-embed-text:latest` (274 MB) - Embedding model

### 2. Document Processing

- **Source Documents:**
  - IPCC AR6 Working Group I Summary for Policymakers
  - IPCC AR6 Synthesis Report Full Volume
  - IPCC AR6 SYR Summary for Policymakers
- Extracted and chunked PDFs into manageable segments
- Stored processed chunks in JSON format

### 3. Vector Database Creation

- Generated embeddings using nomic-embed-text
- Stored embeddings in ChromaDB for efficient similarity search
- Configured retriever with k=4 (returns top 4 relevant chunks)

### 4. RAG Chain Implementation

- Created prompt template for context-aware question answering
- Implemented retrieval mechanism to fetch relevant document sections
- Integrated LLM to generate answers based on retrieved context
- Added fallback response: "I don't know" when answer isn't in context

### 5. API Development

- Built FastAPI backend with `/ask` endpoint
- Implemented error handling and logging
- Returns both generated answers and source documents with metadata

### 6. User Interface

- Developed Streamlit web interface
- Features:
  - Text input for questions
  - Real-time answer generation
  - Expandable source document previews
  - Metadata display for transparency

### 7. Debugging & Fixes

- **Issue:** `AttributeError: 'VectorStoreRetriever' object has no attribute 'get_relevant_documents'`
- **Cause:** API deprecation in newer LangChain versions
- **Solution:** Updated from `retriever.get_relevant_documents()` to `retriever.invoke()`
- **Result:** System now functioning correctly

---

## Key Features

✅ **Privacy-Preserving:** All processing happens locally - no data sent to external APIs  
✅ **Accurate Citations:** Returns source documents with each answer  
✅ **Interactive UI:** User-friendly Streamlit interface  
✅ **Fast Retrieval:** Vector similarity search for relevant context  
✅ **Scalable:** Can be extended with additional documents

---

## System Performance

- **Models Used:**
  - LLM: llama3.1 (4.9 GB)
  - Embeddings: nomic-embed-text (274 MB)
- **Vector DB Size:** ~400 KB (Chroma SQLite)
- **Response Time:** 5-15 seconds per query (depending on complexity)
- **Retrieval:** Top 4 most relevant document chunks per query

---

## Running the Application

1. **Start Ollama:**

   ```powershell
   ollama serve
   ```

2. **Start Backend API:**

   ```powershell
   uvicorn app:app --reload
   ```

3. **Launch Streamlit UI:**

   ```powershell
   streamlit run ui_streamlit.py
   ```

4. **Access:** Open browser to `http://localhost:8501`

---

## Example Use Cases

- "What are the main causes of climate change?"
- "How does climate change affect sea levels?"
- "What is the current state of global warming?"
- "What are the impacts of climate change on ecosystems?"
- "What mitigation strategies does the IPCC recommend?"

---

## Lessons Learned

1. **API Versioning:** LangChain APIs evolve quickly - always check for deprecations
2. **Local LLMs:** Ollama provides excellent performance for privacy-sensitive applications
3. **Vector Search:** ChromaDB offers efficient similarity search with minimal setup
4. **Error Handling:** Proper exception handling is crucial for debugging production issues
5. **Context Window:** Limited retrieval (k=4) balances accuracy with token limits

---

## Future Enhancements

- [ ] Add more IPCC reports to knowledge base
- [ ] Implement conversation history/memory
- [ ] Add citation links to original PDF pages
- [ ] Optimize chunk size for better retrieval accuracy
- [ ] Add streaming responses for real-time feedback
- [ ] Implement caching for frequently asked questions
- [ ] Add multi-language support

---

## Application Screenshots

### User Interface

![Streamlit UI with Example Query](images/RAG.png)

The Streamlit interface provides a clean, intuitive way to interact with the RAG system. Users can:

- Enter natural language questions about climate science
- Receive AI-generated answers based on IPCC documents
- View source documents with expandable previews
- See metadata and citations for transparency

### Project Structure

![Project File Structure](images/struct.png)

The organized project structure includes:

- `app.py` - FastAPI backend
- `ui_streamlit.py` - Streamlit frontend
- `embeddings.py` - Vector database creation
- `ingest.py` - Document processing
- `data/` - Source IPCC PDFs
- `vectordb/` - Persisted ChromaDB
- `chunks/` - Processed document chunks

---

## Conclusion

Successfully built a fully functional local RAG system for querying IPCC climate reports. The system demonstrates the power of combining retrieval-augmented generation with local LLMs to create privacy-preserving, accurate question-answering applications for domain-specific knowledge.

**Status:** ✅ Fully Operational

---

## Technical Specifications

| Component  | Technology | Version/Model           |
| ---------- | ---------- | ----------------------- |
| Python     | CPython    | 3.13                    |
| LLM        | Ollama     | llama3.1:latest         |
| Embeddings | Ollama     | nomic-embed-text:latest |
| Vector DB  | ChromaDB   | Latest                  |
| Framework  | LangChain  | Latest                  |
| API        | FastAPI    | Latest                  |
| UI         | Streamlit  | Latest                  |
| OS         | Windows    | 11                      |
