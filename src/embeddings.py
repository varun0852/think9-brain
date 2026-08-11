import os

from dotenv import load_dotenv
from sentence_transformers import SentenceTransformer


load_dotenv()

MODEL_NAME = os.getenv(
    "EMBEDDING_MODEL",
    "all-MiniLM-L6-v2",
)


class EmbeddingModel:
    """Create semantic embeddings for text."""

    def __init__(self):
        self.model = SentenceTransformer(MODEL_NAME)

    def encode(self, texts: list[str]):
        """Convert text into embedding vectors."""

        return self.model.encode(
            texts,
            convert_to_numpy=True,
            normalize_embeddings=True,
        )