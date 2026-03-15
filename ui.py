import streamlit as st
import requests

# Page Config
st.set_page_config(page_title="Financial Self-RAG", page_icon="📊", layout="wide")

st.title("📊 Financial Report Q&A (Self-RAG)")
st.markdown("""
    Ask questions about the earnings reports. 
    The system will **self-verify** every number against the source PDF to prevent hallucinations.
""")

# Sidebar for Status
with st.sidebar:
    st.header("System Status")
    st.info("Backend: FastAPI (Port 8000)")
    st.info("LLM: Ollama (Llama 3.2)")
    st.info("Embedding: Nomic-Embed-Text")

# Query Input
question = st.text_input("Enter your question (e.g., 'What was TechNova's revenue and growth?'):")

if st.button("Analyze Report"):
    if question:
        with st.spinner("Retrieving data and verifying figures..."):
            try:
                # Call your FastAPI endpoint
                response = requests.post(
                    "http://localhost:8000/ask", 
                    json={"question": question}
                )
                data = response.json()

                if data["status"] == "success":
                    st.success("✅ Verified Answer")
                    st.write(data["answer"])
                    
                    with st.expander("View Audit Details"):
                        st.write(f"Sources consulted: {data.get('sources_consulted')}")
                
                elif data["status"] == "hallucination_detected":
                    st.warning("⚠️ Hallucination Alert!")
                    st.error(f"The model tried to report a value ({data['flagged_value']}) not found in the PDF.")
                    st.markdown("**Raw Answer for Review:**")
                    st.write(data["raw_answer"])
                    
                    with st.expander("View Retrieved Context (Source Data)"):
                        st.text(data["retrieved_context"])
                
            except Exception as e:
                st.error(f"Could not connect to FastAPI. Is it running? Error: {e}")
    else:
        st.warning("Please enter a question first.")