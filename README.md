# RAG Ollama Lab — IPCC Climate Science

A Retrieval-Augmented Generation (RAG) application using Ollama (local LLMs) and LangChain to answer questions about IPCC AR6 climate reports.

## Features

- **Local LLM**: Uses Ollama for privacy-preserving, local language model inference
- **RAG Pipeline**: LangChain-powered retrieval-augmented generation
- **Vector Database**: Chroma for efficient semantic search
- **REST API**: FastAPI backend with `/ask` endpoint
- **Interactive UI**: Streamlit web interface
- **Climate Domain**: IPCC AR6 reports as knowledge base

## Project Structure

```
rag-ollama-ipcc/
├── data/                          # IPCC PDF documents
│   ├── IPCC_AR6_WGI_SPM.pdf
│   ├── IPCC_AR6_SYR_FullVolume.pdf
│   └── IPCC_AR6_SYR_SPM.pdf
├── chunks/                        # Intermediate chunk JSON files
├── vectordb/                      # Persisted Chroma vector database
├── ingest.py                      # PDF extraction & chunking
├── embeddings.py                  # Create embeddings & vector DB
├── app.py                         # FastAPI backend
├── ui_streamlit.py                # Streamlit frontend
├── requirements.txt               # Python dependencies
└── README.md                      # This file
```

## Prerequisites

1. **Python 3.10+** installed
2. **Ollama** installed and running
3. **Git** for version control
4. Sufficient disk space for models and vector database

## Setup Instructions

### 1. Install Ollama

Download and install Ollama from [https://ollama.com](https://ollama.com)

**Windows**: Use the official Windows installer  
**macOS/Linux**:

```bash
curl -fsSL https://ollama.com/install.sh | sh
```

### 2. Start Ollama and Pull Required Models

```bash
# Start Ollama daemon (if not already running)
ollama serve

# In another terminal, pull the required models
ollama pull nomic-embed-text:latest
ollama pull llama3.1
```

**Note**: You can use smaller models if needed (e.g., `llama3.1:7b` or `llama2`)

### 3. Create Python Virtual Environment

```bash
# Create virtual environment
python -m venv .venv

# Activate virtual environment
# Windows PowerShell:
.venv\Scripts\activate
# macOS/Linux:
source .venv/bin/activate
```

### 4. Install Python Dependencies

```bash
pip install -r requirements.txt
```

**Note**: The `unstructured` package may require additional system dependencies. If you encounter issues:

- **Linux**: `apt-get install libmagic-dev poppler-utils tesseract-ocr`
- **macOS**: `brew install libmagic poppler tesseract`
- **Windows**: May require additional setup; see [unstructured docs](https://unstructured-io.github.io/unstructured/)

### 5. Download IPCC PDFs

The PDFs are already downloaded in the `data/` folder:

- IPCC_AR6_WGI_SPM.pdf
- IPCC_AR6_SYR_FullVolume.pdf
- IPCC_AR6_SYR_SPM.pdf

If you need to re-download them:

```bash
curl -o "data/IPCC_AR6_WGI_SPM.pdf" "https://www.ipcc.ch/report/ar6/wg1/downloads/report/IPCC_AR6_WGI_SPM.pdf"
curl -o "data/IPCC_AR6_SYR_FullVolume.pdf" "https://www.ipcc.ch/report/ar6/syr/downloads/report/IPCC_AR6_SYR_FullVolume.pdf"
curl -o "data/IPCC_AR6_SYR_SPM.pdf" "https://www.ipcc.ch/report/ar6/syr/downloads/report/IPCC_AR6_SYR_SPM.pdf"
```

## Running the Application

### Step 1: Ingest PDFs (Extract & Chunk)

```bash
python ingest.py
```

This will:

- Load all PDFs from `data/`
- Split them into chunks (1000 chars with 200 overlap)
- Save chunks as JSON files in `chunks/`

### Step 2: Create Embeddings & Vector Database

```bash
python embeddings.py
```

This will:

- Load all chunks from `chunks/`
- Generate embeddings using Ollama's `nomic-embed-text` model
- Store embeddings in Chroma vector database (`vectordb/`)

**Note**: This may take several minutes depending on the document size.

### Step 3: Start the FastAPI Backend

```bash
uvicorn app:app --reload --port 8000
```

The API will be available at `http://localhost:8000`

API endpoints:

- `GET /` - API information
- `POST /ask` - Ask a question (JSON body: `{"question": "your question"}`)

### Step 4: Start the Streamlit Frontend

In a new terminal (with virtual environment activated):

```bash
streamlit run ui_streamlit.py
```

The web interface will open in your browser (typically `http://localhost:8501`)

## Usage

1. Open the Streamlit interface in your browser
2. Type a question about climate science in the input field
3. Click "Ask" to get an answer based on IPCC reports
4. View the answer and source documents used

### Example Questions

- What is the current state of global warming?
- What are the main greenhouse gases?
- How does climate change affect sea levels?
- What are the impacts of climate change on ecosystems?
- What mitigation strategies does the IPCC recommend?

## Design Choices

### Chunking Strategy

- **Chunk Size**: 1000 characters
- **Overlap**: 200 characters
- **Method**: RecursiveCharacterTextSplitter (respects document structure)

### Embedding Model

- **Model**: `nomic-embed-text:latest`
- **Reason**: Optimized for retrieval tasks, runs efficiently on CPU

### LLM

- **Model**: `llama3.1`
- **Temperature**: 0.0 (deterministic, factual responses)

### Retriever

- **Search Type**: Similarity search
- **k**: 4 (retrieve top 4 most relevant chunks)

## Troubleshooting

### Ollama Connection Issues

- Ensure Ollama is running: `ollama serve`
- Check if models are installed: `ollama list`

### Import Errors with `unstructured`

- Install system dependencies (see Setup step 4)
- Alternative: Use `PyPDF2` directly (modify `ingest.py`)

### Out of Memory Errors

- Use smaller models (e.g., `llama2:7b`)
- Reduce chunk size and k value
- Process PDFs one at a time

### API Not Responding

- Verify backend is running on port 8000
- Check for errors in the terminal running uvicorn
- Ensure vector database was created successfully

## Project Requirements

See `requirements.txt` for full dependency list. Key packages:

- `langchain` - RAG framework
- `langchain-ollama` - Ollama integration
- `chromadb` - Vector database
- `fastapi` - API framework
- `streamlit` - Web UI
- `unstructured` - PDF processing

## Additional Resources

- [Ollama Documentation](https://ollama.com)
- [LangChain Documentation](https://python.langchain.com)
- [IPCC Reports](https://www.ipcc.ch/reports/)
- [Chroma Documentation](https://docs.trychroma.com/)

## License

Educational project for learning RAG systems with local LLMs.
