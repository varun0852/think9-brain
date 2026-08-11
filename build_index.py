from src.knowledge import process_document
from src.retriever import Retriever


DOCUMENTS = [
    (
        "data/sample_documents/vendor_decision.txt",
        "Brand A",
        "decision",
    ),
    (
        "data/sample_documents/launch_sop.txt",
        "All Brands",
        "sop",
    ),
    (
        "data/sample_documents/brand_history.txt",
        "Brand A",
        "brand_history",
    ),
]


def main():
    all_chunks = []

    for file_path, brand, document_type in DOCUMENTS:
        chunks = process_document(
            file_path=file_path,
            brand=brand,
            document_type=document_type,
        )

        all_chunks.extend(chunks)

    print(
        f"Created {len(all_chunks)} knowledge chunks."
    )

    retriever = Retriever(
        index_path="vectorstore/faiss.index",
        metadata_path="vectorstore/metadata.pkl",
    )

    retriever.index_documents(all_chunks)

    print("Knowledge index created successfully.")


if __name__ == "__main__":
    main()