# app.py
from fastapi import FastAPI
from pydantic import BaseModel
from langchain_ollama import ChatOllama, OllamaEmbeddings
from langchain_community.vectorstores import Chroma
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnablePassthrough

app = FastAPI(title="RAG IPCC Climate Science API")

# Load vector DB and set up retriever
print("Loading vector database...")
embedding_fn = OllamaEmbeddings(model="nomic-embed-text:latest")
vectordb = Chroma(
    persist_directory="vectordb",
    embedding_function=embedding_fn
)
retriever = vectordb.as_retriever(
    search_type="similarity",
    search_kwargs={"k": 4}
)

# Initialize LLM
print("Initializing LLM...")
llm = ChatOllama(model="llama3.1", temperature=0.0)

# Create prompt template
prompt = ChatPromptTemplate.from_template(
    """Use the following context to answer the question. If the answer is not in the context, say 'I don't know.'

Context:
{context}

Question: {question}

Answer:"""
)

# Create RAG chain
def format_docs(docs):
    return "\n\n".join(doc.page_content for doc in docs)

rag_chain = (
    {"context": retriever | format_docs, "question": RunnablePassthrough()}
    | prompt
    | llm
    | StrOutputParser()
)

print("API ready!")


class QueryIn(BaseModel):
    question: str


@app.get("/")
def root():
    """Root endpoint."""
    return {
        "message": "RAG IPCC Climate Science API",
        "endpoints": {
            "/ask": "POST - Ask a question about IPCC reports"
        }
    }


@app.post("/ask")
def ask(q: QueryIn):
    """
    Ask a question about the IPCC climate reports.
    Returns the answer and source documents.
    """
    try:
        # Get relevant documents
        source_docs = retriever.invoke(q.question)
        
        # Get answer from RAG chain
        answer = rag_chain.invoke(q.question)
        
        # Format sources
        sources = [
            {
                "content": doc.page_content[:200] + "...",  # Preview of source
                "metadata": doc.metadata
            }
            for doc in source_docs
        ]
        
        return {
            "answer": answer,
            "sources": sources,
            "num_sources": len(sources)
        }
    except Exception as e:
        import traceback
        error_details = traceback.format_exc()
        print(f"Error in /ask endpoint: {error_details}")
        return {
            "error": str(e),
            "details": error_details
        }
