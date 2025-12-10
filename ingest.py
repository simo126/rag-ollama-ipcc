# ingest.py
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
import os
import glob
import json

def load_and_split(pdf_path, chunk_size=1000, chunk_overlap=200):
    """Load a PDF and split it into chunks."""
    loader = PyPDFLoader(pdf_path)
    docs = loader.load()
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=chunk_size,
        chunk_overlap=chunk_overlap
    )
    split_docs = splitter.split_documents(docs)
    return split_docs

def main():
    """Main function to process all PDFs in data/ directory."""
    os.makedirs("chunks", exist_ok=True)
    
    for p in glob.glob("data/*.pdf"):
        print(f"Processing {p}...")
        docs = load_and_split(p)
        
        # Convert documents to JSON-serializable format
        out = [
            {
                "page_content": d.page_content,
                "metadata": d.metadata
            }
            for d in docs
        ]
        
        # Save chunks to JSON file
        fn = os.path.join("chunks", os.path.basename(p) + ".json")
        with open(fn, "w", encoding="utf8") as f:
            json.dump(out, f, indent=2)
        
        print(f"Saved {len(out)} chunks to {fn}")
    
    print("\nIngestion complete!")

if __name__ == "__main__":
    main()
