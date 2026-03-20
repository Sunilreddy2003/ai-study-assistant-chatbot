import streamlit as st
from utils.file_loader import load_pdf
from utils.rag import add_document, retrieve
from utils.web_search import search_web
from models.llm import generate_response

st.set_page_config(page_title="AI Study Assistant", layout="wide")

st.title("📚 AI Study Assistant Chatbot")

# Upload PDF
uploaded_file = st.file_uploader("Upload Study Material (PDF)", type="pdf")

if uploaded_file:
    text = load_pdf(uploaded_file)
    add_document(text)
    st.success("✅ Document processed successfully!")

# Mode selection
mode = st.radio("Select Response Mode:", ["Concise", "Detailed"])

# User input
query = st.text_input("Ask your question:")

if query:
    with st.spinner("Thinking... 🤔"):

        context = retrieve(query)

        # If no result from PDF → use web search
        if context:
            source = "📄 Document (RAG)"
        else:
            context = search_web(query)
            source = "🌐 Web Search"

        prompt = f"""
        You are an AI Study Assistant.

        Mode: {mode}

        Context: {context}

        Question: {query}

        Instructions:
        - If mode is Concise → give short answer
        - If mode is Detailed → explain clearly with examples

        Answer:
        """

        response = generate_response(prompt)

    st.write("### 📌 Answer:")
    st.write(response)

    st.write(f"**Source:** {source}")