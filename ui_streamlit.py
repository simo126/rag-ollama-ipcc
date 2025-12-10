# ui_streamlit.py
import streamlit as st
import requests

# Set page configuration
st.set_page_config(
    page_title="RAG IPCC Climate Science",
    page_icon="🌍",
    layout="wide"
)

st.title("🌍 RAG Demo — IPCC AR6 (Ollama + LangChain)")
st.markdown("""
Ask questions about climate science based on the IPCC AR6 reports.
The system uses retrieval-augmented generation (RAG) to provide answers based on official IPCC documents.
""")

# API endpoint
API_URL = "http://localhost:8000/ask"

# Create input field
question = st.text_input(
    "Ask a question about the IPCC reports:",
    placeholder="e.g., What are the main causes of climate change?"
)

# Create button
if st.button("Ask", type="primary") and question:
    with st.spinner("Searching IPCC documents and generating answer..."):
        try:
            # Make API request
            response = requests.post(
                API_URL,
                json={"question": question}
            )
            
            if response.ok:
                data = response.json()
                
                # Display answer
                st.subheader("Answer")
                st.write(data["answer"])
                
                # Display sources
                st.subheader(f"Sources ({data['num_sources']} documents)")
                
                for idx, source in enumerate(data["sources"], 1):
                    with st.expander(f"Source {idx}"):
                        st.markdown(f"**Preview:** {source['content']}")
                        st.json(source["metadata"])
            else:
                st.error(f"API error: {response.status_code}")
                st.write(response.text)
                
        except requests.exceptions.ConnectionError:
            st.error("❌ Cannot connect to the API. Make sure the backend is running on http://localhost:8000")
            st.info("Run: `uvicorn app:app --reload --port 8000`")
        except Exception as e:
            st.error(f"Error: {str(e)}")

# Sidebar with information
with st.sidebar:
    st.header("About")
    st.markdown("""
    This RAG application uses:
    - **Ollama** for local LLMs
    - **LangChain** for RAG pipeline
    - **Chroma** for vector storage
    - **FastAPI** for the backend
    - **Streamlit** for the UI
    
    ### IPCC Documents
    - AR6 Working Group I SPM
    - AR6 Synthesis Report Full Volume
    - AR6 SYR Summary for Policymakers
    """)
    
    st.header("Example Questions")
    st.markdown("""
    - What is the current state of global warming?
    - What are the main greenhouse gases?
    - How does climate change affect sea levels?
    - What are the impacts of climate change on ecosystems?
    - What mitigation strategies does the IPCC recommend?
    """)
