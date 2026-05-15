
import os
import tempfile
from langchain_core import chat_history
import streamlit as st

import sys
import os



if "chat_history" not in st.session_state:
    st.session_state.chat_history = []



sys.path.append(
    os.path.abspath(
        os.path.join(os.path.dirname(__file__), "..")
    )
)

from backend.highlight_utils import (
    highlight_query_terms
)

from backend.html_utils import make_citations_clickable

from backend.rag_pipeline import (
    ingest_pdf,
    ingest_multiple_pdfs
)

from backend.generation_pipeline import (
    generate_grounded_summary,
    stream_grounded_summary
)



st.set_page_config(
    page_title="SUnsET RAG",
    page_icon="🌇",
    layout="wide"
)


# ---------- CUSTOM CSS ----------

st.markdown("""
<style>

.main {
    background-color: #0E1117;
    color: white;
}

.stTextInput > div > div > input {
    background-color: #1E1E1E;
    color: white;
    border-radius: 10px;
}

.stTextArea textarea {
    background-color: #1E1E1E;
    color: white;
}

.stButton>button {
    background: linear-gradient(to right, #FF4B4B, #FF6B6B);
    color: white;
    border-radius: 10px;
    border: none;
    padding: 0.6rem 1.2rem;
    font-weight: bold;
}

.citation-card {
    background-color: #1E1E1E;
    padding: 15px;
    border-radius: 12px;
    margin-bottom: 12px;
    border-left: 5px solid #FF4B4B;
}

.summary-box {
    background-color: #1A1A1A;
    padding: 20px;
    border-radius: 15px;
    border: 1px solid #333;
}

.title-style {
    font-size: 3rem;
    font-weight: 800;
    text-align: center;
    margin-bottom: 10px;
}

.subtitle-style {
    text-align: center;
    color: #AAAAAA;
    margin-bottom: 30px;
}

</style>
""", unsafe_allow_html=True)


# ---------- HEADER ----------

st.markdown(
    '<div class="title-style">🌇 SUnsET RAG</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle-style">Evidence-Grounded Long Context Summarization using Groq + RAG</div>',
    unsafe_allow_html=True
)


# ---------- SIDEBAR ----------

with st.sidebar:

    st.header("⚙️ Configuration")

    st.markdown("---")

    st.markdown("""
    ### Features
    - PDF Upload
    - Semantic Retrieval
    - Evidence Attribution
    - Citation Mapping
    - Groq LLM Generation
    """)

    st.markdown("---")

    st.info(
        "Built using Streamlit + FAISS + Groq + LangChain"
    )

    
    if st.button("🗑️ Clear Chat History"):

        st.session_state.chat_history = []

        st.rerun()


# ---------- PDF UPLOAD ----------

uploaded_files = st.file_uploader(
    "📄 Upload PDFs",
    type=["pdf"],
    accept_multiple_files=True
)


if uploaded_files:

    pdf_paths = []

    for uploaded_file in uploaded_files:

        with tempfile.NamedTemporaryFile(
            delete=False,
            suffix=".pdf"
        ) as tmp_file:

            tmp_file.write(uploaded_file.read())

            pdf_paths.append({
                "path": tmp_file.name,
                "name": uploaded_file.name
            })

    with st.spinner("🔄 Processing PDFs..."):

        ingest_multiple_pdfs(pdf_paths)

    st.success("✅ PDF processed successfully!")

    
    if len(st.session_state.chat_history) > 0:

        st.markdown("## 💬 Conversation")

        for chat in st.session_state.chat_history:

            with st.chat_message("user"):
                st.write(chat["user"])

            with st.chat_message("assistant"):
                st.write(chat["assistant"])


    # ---------- QUERY INPUT ----------

    query = st.text_input(
        "💬 Ask a question about the document"
    )


    
    
    if st.button("Generate Grounded Summary"):

        if query.strip() == "":

            st.warning("Please enter a query.")

        else:

            import re

            from backend.citation_utils import map_citations_to_sources

            with st.spinner("🧠 Generating evidence-grounded response..."):

                stream, chunks = stream_grounded_summary(
                    query=query,
                    chat_history=st.session_state.chat_history
                )

                st.markdown("## 📘 Grounded Summary")

                response_placeholder = st.empty()

                full_response = ""

                for token in stream:

                    full_response += token

                # ---------------- CLEAN RESPONSE ----------------

                clean_response = full_response

                if "SUMMARY:" in clean_response:

                    clean_response = clean_response.split(
                        "SUMMARY:"
                    )[-1].strip()

                # remove old broken href tags
                clean_response = re.sub(
                    r"<a.*?>",
                    "",
                    clean_response
                )

                clean_response = re.sub(
                    r"</a>",
                    "",
                    clean_response
                )

                # ---------------- DISPLAY SUMMARY ----------------

                clickable_summary = make_citations_clickable(
                    clean_response
                )

                response_placeholder.markdown(
                    f"""
                <div class="summary-box">
                {clickable_summary}
                </div>
                """,
                    unsafe_allow_html=True
                )

            # ---------------- CITATION MAPPING ----------------

            citation_map = map_citations_to_sources(
                response=clean_response,
                chunks=chunks
            )

            st.markdown("## 📚 Evidence Citations")

            if len(citation_map) == 0:

                st.warning("No citations detected.")

            else:

                for citation_id, citation_data in citation_map.items():

                    highlighted_text = highlight_query_terms(
                        citation_data["text"],
                        query
                    )

                    citation_html = f"""
                    <div class="citation-card" id="citation-{citation_id}">

                    <h4>📌 Citation [{citation_id}]</h4>

                    <p>
                    {highlighted_text}
                    </p>

                    </div>
                    """
                    st.markdown(
                        citation_html,
                        unsafe_allow_html=True
                    )

            # ---------------- SAVE CHAT HISTORY ----------------

            st.session_state.chat_history.append({
                "user": query,
                "assistant": clean_response
            })
