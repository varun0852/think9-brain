from src.retriever import Retriever


INDEX_PATH = "vectorstore/faiss.index"
METADATA_PATH = "vectorstore/metadata.pkl"


def get_retriever():
    retriever = Retriever(
        index_path=INDEX_PATH,
        metadata_path=METADATA_PATH,
    )

    retriever.vector_store.load()

    return retriever


def test_vendor_question_retrieves_decision():
    retriever = get_retriever()

    results = retriever.search(
        "Why did Think9 choose Vendor Y?",
        top_k=3,
    )

    assert results

    assert (
        results[0]["metadata"]["source"]
        == "vendor_decision.txt"
    )


def test_sop_question_retrieves_sop():
    retriever = get_retriever()

    results = retriever.search(
        "What are the requirements before launching a product?",
        top_k=3,
    )

    assert results

    sources = [
        result["metadata"]["source"]
        for result in results
    ]

    assert "launch_sop.txt" in sources


def test_unrelated_question_returns_no_results():
    retriever = get_retriever()

    results = retriever.search(
        "What was the company's decision about hiring 500 engineers?",
        top_k=3,
    )

    assert results == []