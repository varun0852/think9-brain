from src.embeddings import EmbeddingModel
from src.vector_store import VectorStore


class Retriever:
    """Retrieve relevant organizational knowledge."""

    def __init__(
        self,
        index_path: str,
        metadata_path: str,
    ):
        self.embedding_model = EmbeddingModel()

        self.vector_store = VectorStore(
            index_path=index_path,
            metadata_path=metadata_path,
        )

    def index_documents(self, chunks):
        """Create and persist the knowledge index."""

        texts = [
            chunk["text"]
            for chunk in chunks
        ]

        embeddings = self.embedding_model.encode(
            texts
        )

        metadata = chunks

        self.vector_store.build(
            embeddings,
            metadata,
        )

        self.vector_store.save()

    def search(
        self,
        query: str,
        top_k: int = 5,
        score_threshold: float = 0.30,
    ):
        """Search organizational knowledge."""

        query_embedding = self.embedding_model.encode(
            [query]
        )

        results = self.vector_store.search(
            query_embedding,
            top_k=top_k,
        )

        filtered_results = [
            result
            for result in results
            if result["score"] >= score_threshold
        ]

        return filtered_results