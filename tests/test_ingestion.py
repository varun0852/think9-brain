from src.chunker import chunk_text
from src.parser import extract_document


def test_txt_extraction():
    text = extract_document(
        "data/sample_documents/vendor_decision.txt"
    )

    assert text
    assert "Vendor Y" in text


def test_chunking():
    text = "word " * 2000

    chunks = chunk_text(text)

    assert len(chunks) > 1
    assert all(chunks)