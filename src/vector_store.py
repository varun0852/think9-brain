from pathlib import Path
import pickle

import faiss
import numpy as np


class VectorStore:
    """FAISS-based vector store with metadata."""

    def __init__(self, index_path: str, metadata_path: str):
        self.index_path = Path(index_path)
        self.metadata_path = Path(metadata_path)

        self.index = None
        self.metadata = []

    def build(self, embeddings, metadata):
        """Build a FAISS index from embeddings."""

        embeddings = np.asarray(
            embeddings,
            dtype="float32",
        )

        dimension = embeddings.shape[1]

        self.index = faiss.IndexFlatIP(dimension)

        self.index.add(embeddings)

        self.metadata = metadata

    def save(self):
        """Persist the FAISS index and metadata."""

        if self.index is None:
            raise ValueError("Index has not been built.")

        self.index_path.parent.mkdir(
            parents=True,
            exist_ok=True,
        )

        faiss.write_index(
            self.index,
            str(self.index_path),
        )

        with open(
            self.metadata_path,
            "wb",
        ) as file:
            pickle.dump(self.metadata, file)

    def load(self):
        """Load the FAISS index and metadata."""

        if not self.index_path.exists():
            raise FileNotFoundError(
                f"FAISS index not found: {self.index_path}"
            )

        if not self.metadata_path.exists():
            raise FileNotFoundError(
                f"Metadata not found: {self.metadata_path}"
            )

        self.index = faiss.read_index(
            str(self.index_path)
        )

        with open(
            self.metadata_path,
            "rb",
        ) as file:
            self.metadata = pickle.load(file)

    def search(self, query_embedding, top_k=5):
        """Return the most relevant documents."""

        if self.index is None:
            raise ValueError("Index is not loaded.")

        query_embedding = np.asarray(
            query_embedding,
            dtype="float32",
        )

        if query_embedding.ndim == 1:
            query_embedding = query_embedding.reshape(1, -1)

        scores, indices = self.index.search(
            query_embedding,
            top_k,
        )

        results = []

        for score, index in zip(
            scores[0],
            indices[0],
        ):
            if index == -1:
                continue

            results.append(
                {
                    "score": float(score),
                    "metadata": self.metadata[index],
                }
            )

        return results