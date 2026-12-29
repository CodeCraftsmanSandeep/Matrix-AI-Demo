"""Streamlit entrypoint for Matrix AI."""

from __future__ import annotations

import io
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SRC = ROOT / "src"
if str(SRC) not in sys.path:
    sys.path.insert(0, str(SRC))

import streamlit as st
from dotenv import load_dotenv

from matrix_ai.config import APP_NAME, APP_TAGLINE, MAX_FILES, groq_api_key
from matrix_ai.documents import Document, DocumentError, decode_bytes, load_directory
from matrix_ai.llm import LLMError
from matrix_ai.parser import MatrixParseError
from matrix_ai.pipeline import run_analysis

load_dotenv()

SAMPLE_DIR = Path(__file__).resolve().parent / "Sample-data" / "Example1"

st.set_page_config(page_title=APP_NAME, page_icon="🧮", layout="wide")

st.markdown(
    """
    <style>
      .block-container { padding-top: 1.4rem; }
      .hero {
        padding: 1.4rem 1.6rem;
        border-radius: 18px;
        background: linear-gradient(135deg, #07111f 0%, #10243f 55%, #0b3b3a 100%);
        color: #f4fbff;
        margin-bottom: 1.2rem;
      }
      .hero h1 {
        margin: 0;
        font-size: 2.6rem;
        letter-spacing: 0.04em;
      }
      .hero p { margin: 0.45rem 0 0; color: #c9e7e4; }
    </style>
    <div class="hero">
      <h1>MATRIX AI</h1>
      <p>Compare documents as a structured matrix, not a chat transcript.</p>
    </div>
    """,
    unsafe_allow_html=True,
)

with st.sidebar:
    st.header("Run settings")
    st.write(APP_TAGLINE)
    st.caption(f"Upload 1 to {MAX_FILES} `.txt` files, or load the sample pack.")
    if groq_api_key():
        st.success("GROQ_API_KEY detected")
    else:
        st.warning("Set GROQ_API_KEY in `.env` before analyzing.")
    load_sample = st.button("Load sample companies", use_container_width=True)
    st.markdown("Sample query:")
    st.code("Compare revenue, margins, funding, and unique metrics.", language="text")

query = st.text_input(
    "Ask the matrix",
    placeholder="Compare financial strength, funding, and standout metrics.",
)
uploaded_files = st.file_uploader(
    "Choose text files",
    type="txt",
    accept_multiple_files=True,
)

documents: list[Document] = []
if load_sample:
    try:
        documents = load_directory(SAMPLE_DIR)
        st.session_state["sample_documents"] = documents
        st.info(f"Loaded {len(documents)} sample files from Sample-data/Example1.")
    except DocumentError as exc:
        st.error(str(exc))
elif "sample_documents" in st.session_state and not uploaded_files:
    documents = st.session_state["sample_documents"]

if uploaded_files:
    try:
        documents = [
            Document(
                name=uploaded.name,
                text=decode_bytes(uploaded.getvalue(), uploaded.name),
            )
            for uploaded in uploaded_files
        ]
        st.session_state.pop("sample_documents", None)
    except DocumentError as exc:
        st.error(str(exc))
        documents = []

if documents:
    st.subheader("Documents in this run")
    st.dataframe(
        [
            {
                "File": document.name,
                "Words": document.word_count,
                "Characters": document.char_count,
            }
            for document in documents
        ],
        use_container_width=True,
        hide_index=True,
    )

analyze = st.button("Build matrix", type="primary")
if analyze:
    try:
        with st.spinner("Building the comparison matrix..."):
            result = run_analysis(query, documents)
    except (DocumentError, LLMError, MatrixParseError, ValueError) as exc:
        st.error(str(exc))
    else:
        st.subheader("Comparison matrix")
        st.dataframe(result.matrix, use_container_width=True, hide_index=True)
        csv_buffer = io.StringIO()
        result.matrix.to_csv(csv_buffer, index=False)
        st.download_button(
            "Download CSV",
            data=csv_buffer.getvalue(),
            file_name="matrix-ai.csv",
            mime="text/csv",
        )
        with st.expander("Raw model output"):
            st.code(result.raw_model_output)
