# embeddings.py
from langchain_ollama import OllamaEmbeddings
from langchain_community.vectorstores import Chroma
from langchain_core.documents import Document
import json
import os
import time

def embed_and_store(chunks_dir="chunks", persist_directory="vectordb", batch_size=50):
    """
    Load chunks from JSON files, create embeddings, and store in vector DB.
    Process in smaller batches to avoid connection issues.
    """
    print("Initializing Ollama embeddings...")
    embedder = OllamaEmbeddings(model="nomic-embed-text:latest")
    
    documents = []
    
    print(f"Loading chunks from {chunks_dir}...")
    for fn in os.listdir(chunks_dir):
        if not fn.endswith(".json"):
            continue
        
        file_path = os.path.join(chunks_dir, fn)
        print(f"  Loading {fn}...")
        
        with open(file_path, "r", encoding="utf8") as f:
            items = json.load(f)
        
        for it in items:
            # Create Document objects for LangChain
            doc = Document(
                page_content=it["page_content"],
                metadata=it.get("metadata", {})
            )
            documents.append(doc)
    
    print(f"\nTotal documents to embed: {len(documents)}")
    print(f"Processing in batches of {batch_size}...")
    
    # Initialize Chroma DB
    vectordb = Chroma(
        embedding_function=embedder,
        persist_directory=persist_directory
    )
    
    # Process documents in batches
    for i in range(0, len(documents), batch_size):
        batch = documents[i:i+batch_size]
        batch_num = (i // batch_size) + 1
        total_batches = (len(documents) + batch_size - 1) // batch_size
        
        print(f"Processing batch {batch_num}/{total_batches} ({len(batch)} documents)...")
        
        try:
            vectordb.add_documents(batch)
            time.sleep(1)  # Small delay between batches
        except Exception as e:
            print(f"Error in batch {batch_num}: {e}")
            print("Retrying in 3 seconds...")
            time.sleep(3)
            try:
                vectordb.add_documents(batch)
            except Exception as e2:
                print(f"Failed again: {e2}")
                print("Continuing with next batch...")
                continue
    
    print("\nPersisting vector store...")
    vectordb.persist()
    
    print(f"Vector store created and saved to {persist_directory}")
    return vectordb

if __name__ == "__main__":
    embed_and_store()
