from pathlib import Path

from src.chunker import chunk_text
from src.parser import extract_document
from src.metadata import infer_brand


def process_document(
    file_path: str,
    brand: str,
    document_type: str,
):
    """Convert a document into searchable knowledge chunks."""

    text = extract_document(file_path)

    # --------------------------------------------------
    # Infer a more specific brand from document content
    # --------------------------------------------------

    detected_brand = infer_brand(
        filename=Path(file_path).name,
        text=text,
    )

    # Only replace the supplied brand when the content
    # provides a more specific brand than "All Brands".
    if detected_brand != "All Brands":
        brand = detected_brand

    chunks = chunk_text(text)

    source = Path(file_path).name

    documents = []

    for chunk_id, chunk in enumerate(chunks):
        documents.append(
            {
                "text": chunk,
                "source": source,
                "brand": brand,
                "document_type": document_type,
                "chunk_id": chunk_id,
            }
        )

    return documents