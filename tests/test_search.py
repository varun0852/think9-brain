from src.retriever import Retriever


def main():
    retriever = Retriever(
        index_path="vectorstore/faiss.index",
        metadata_path="vectorstore/metadata.pkl",
    )

    retriever.vector_store.load()

    query = "Why did Think9 choose Vendor Y?"

    results = retriever.search(
        query,
        top_k=3,
    )

    print("\nSEARCH RESULTS\n")

    for result in results:
        metadata = result["metadata"]

        print(
            f"Score: {result['score']:.4f}"
        )

        print(
            f"Source: {metadata['source']}"
        )

        print(
            f"Brand: {metadata['brand']}"
        )

        print(
            f"Type: {metadata['document_type']}"
        )

        print(
            f"Text: {metadata['text']}"
        )

        print("-" * 60)


if __name__ == "__main__":
    main()