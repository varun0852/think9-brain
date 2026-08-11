import os
import tempfile
from pathlib import Path

import streamlit as st
from dotenv import load_dotenv

from src.knowledge import process_document
from src.agent import Think9Agent
from src.retriever import Retriever
from src.metadata import (
    infer_brand,
    infer_document_type,
)

load_dotenv()


# --------------------------------------------------
# Configuration
# --------------------------------------------------

INDEX_PATH = "vectorstore/faiss.index"
METADATA_PATH = "vectorstore/metadata.pkl"


# --------------------------------------------------
# Page configuration
# --------------------------------------------------

st.set_page_config(
    page_title="Think9 Brain",
    page_icon="🧠",
    layout="wide",
)


# --------------------------------------------------
# Custom branding
# --------------------------------------------------

st.markdown(
    """
    <style>

    .think9-title {
        font-size: 2.6rem;
        font-weight: 700;
        margin-bottom: 0.2rem;
    }

    .think9-accent {
        color: #ff4fa3;
    }

    .think9-subtitle {
        color: #a8adb8;
        font-size: 1rem;
        margin-bottom: 1rem;
    }

    .think9-badge {
        display: inline-block;
        padding: 0.35rem 0.75rem;
        border: 1px solid #ff4fa3;
        border-radius: 999px;
        color: #ff4fa3;
        font-size: 0.8rem;
        font-weight: 600;
        margin-bottom: 1rem;
    }

    .sidebar-brand-title {
        font-size: 1.15rem;
        font-weight: 700;
        text-align: center;
    }

    .sidebar-brand-subtitle {
        font-size: 0.75rem;
        color: #a8adb8;
        text-align: center;
        margin-top: 0.2rem;
        margin-bottom: 1.5rem;
    }

    </style>
    """,
    unsafe_allow_html=True,
)


# --------------------------------------------------
# Sidebar branding
# --------------------------------------------------

st.sidebar.markdown(
    """
    <div class="sidebar-brand-title">
        🧠 Think9 Brain
    </div>

    <div class="sidebar-brand-subtitle">
        Central Knowledge Layer
    </div>
    """,
    unsafe_allow_html=True,
)


# --------------------------------------------------
# Main branding
# --------------------------------------------------

st.markdown(
    """
    <div class="think9-title">
        🧠 Think9 <span class="think9-accent">Brain</span>
    </div>

    <div class="think9-subtitle">
        Institutional Memory & Decision Intelligence
    </div>

    <div class="think9-badge">
        AI & Intelligence Challenge — Prototype
    </div>
    """,
    unsafe_allow_html=True,
)


st.markdown(
    """
    Think9 Brain helps teams retrieve organizational knowledge,
    past decisions, SOPs, and brand context in seconds —
    turning scattered information into actionable institutional memory.
    """
)


# --------------------------------------------------
# Knowledge Base
# --------------------------------------------------

st.sidebar.header("Knowledge Base")

st.sidebar.markdown(
    """
    <div style="
        color:#a8adb8;
        font-size:0.85rem;
        margin-bottom:0.8rem;
    ">
        Upload internal documents to create the searchable
        Think9 knowledge layer.
    </div>
    """,
    unsafe_allow_html=True,
)


uploaded_files = st.sidebar.file_uploader(
    "Upload Think9 documents",
    type=["pdf", "txt"],
    accept_multiple_files=True,
)


if uploaded_files:

    st.sidebar.success(
        f"{len(uploaded_files)} document(s) uploaded."
    )

    if st.sidebar.button("Build Knowledge Base"):

        all_chunks = []

        for uploaded_file in uploaded_files:

            suffix = Path(
                uploaded_file.name
            ).suffix

            with tempfile.NamedTemporaryFile(
                delete=False,
                suffix=suffix,
            ) as temp_file:

                temp_file.write(
                    uploaded_file.getbuffer()
                )

                temp_path = temp_file.name

            # ------------------------------------------
            # Initial metadata inference
            # ------------------------------------------

            brand = infer_brand(
                uploaded_file.name
            )

            document_type = infer_document_type(
                uploaded_file.name
            )

            # ------------------------------------------
            # Process document
            #
            # process_document() also checks document
            # content for a specific brand.
            # ------------------------------------------

            chunks = process_document(
                file_path=temp_path,
                brand=brand,
                document_type=document_type,
            )

            # Preserve original uploaded filename.

            for chunk in chunks:
                chunk["source"] = uploaded_file.name

            all_chunks.extend(chunks)

            os.remove(temp_path)

        # ----------------------------------------------
        # Create knowledge index
        # ----------------------------------------------

        retriever = Retriever(
            index_path=INDEX_PATH,
            metadata_path=METADATA_PATH,
        )

        retriever.index_documents(
            all_chunks
        )

        st.sidebar.success(
            f"Knowledge base created with "
            f"{len(all_chunks)} chunks."
        )


# --------------------------------------------------
# Question Answering
# --------------------------------------------------

st.subheader("Ask Think9 Brain")

question = st.text_input(
    "Ask an operational or organizational question",
    placeholder="Why did we choose Vendor Y?",
)


if st.button("Ask Brain"):

    if not question.strip():

        st.warning(
            "Please enter a question."
        )

    elif not Path(INDEX_PATH).exists():

        st.error(
            "Knowledge base not found. "
            "Upload documents and build the "
            "knowledge base first."
        )

    else:

        with st.spinner(
            "Searching Think9 knowledge..."
        ):

            agent = Think9Agent(
                index_path=INDEX_PATH,
                metadata_path=METADATA_PATH,
            )

            result = agent.answer(
                question=question,
                top_k=3,
            )

        # ------------------------------------------
        # Answer
        # ------------------------------------------

        st.subheader("Answer")

        st.write(
            result["answer"]
        )

        # ------------------------------------------
        # Evidence
        # ------------------------------------------

        if result["sources"]:

            st.subheader("Evidence")

            st.caption(
                "Retrieved organizational knowledge used "
                "to ground the answer."
            )

            for source in result["sources"]:

                st.markdown(
                    f"""
                    **📄 {source['source']}**

                    Brand: {source['brand']}  
                    Document type: {source['document_type']}  
                    Retrieval relevance: {source['score']:.2f}
                    """
                )

                st.divider()


# --------------------------------------------------
# Footer
# --------------------------------------------------

st.divider()

st.markdown(
    "Think9 Brain · Institutional Memory & Decision Intelligence"
)

st.caption(
    "Prototype built for the Think9 AI & Intelligence Challenge"
)

st.caption(
    "Built by Varun"
)