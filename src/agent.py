import os

from dotenv import load_dotenv
from groq import Groq

from src.prompts import (
    SYSTEM_PROMPT,
    build_user_prompt,
)
from src.retriever import Retriever


load_dotenv()


class Think9Agent:
    """Agent responsible for answering questions
    using retrieved Think9 knowledge.
    """

    def __init__(
        self,
        index_path: str,
        metadata_path: str,
    ):
        api_key = os.getenv("GROQ_API_KEY")

        if not api_key:
            raise ValueError(
                "GROQ_API_KEY is not configured."
            )

        self.client = Groq(
            api_key=api_key
        )

        self.model = os.getenv(
            "GROQ_MODEL",
            "llama-3.3-70b-versatile",
        )

        self.retriever = Retriever(
            index_path=index_path,
            metadata_path=metadata_path,
        )

        self.retriever.vector_store.load()

    def answer(
        self,
        question: str,
        top_k: int = 3,
    ):
        """Retrieve knowledge and generate a grounded answer."""

        results = self.retriever.search(
            query=question,
            top_k=top_k,
            score_threshold=0.30,
        )

        if not results:
            return {
                "answer": (
                    "I couldn't find relevant information "
                    "in the available Think9 knowledge."
                ),
                "sources": [],
            }

        context_parts = []

        sources = []

        for result in results:
            metadata = result["metadata"]

            context_parts.append(
                f"""
SOURCE: {metadata['source']}
BRAND: {metadata['brand']}
TYPE: {metadata['document_type']}

CONTENT:
{metadata['text']}
"""
            )

            sources.append(
                {
                    "source": metadata["source"],
                    "brand": metadata["brand"],
                    "document_type": metadata[
                        "document_type"
                    ],
                    "score": result["score"],
                }
            )

        context = "\n".join(context_parts)

        response = self.client.chat.completions.create(
            model=self.model,
            messages=[
                {
                    "role": "system",
                    "content": SYSTEM_PROMPT,
                },
                {
                    "role": "user",
                    "content": build_user_prompt(
                        question,
                        context,
                    ),
                },
            ],
            temperature=0.1,
        )

        answer = response.choices[0].message.content

        return {
            "answer": answer,
            "sources": sources,
        }