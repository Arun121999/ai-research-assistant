
import requests

from app.core.config import (
    OLLAMA_BASE_URL,
    EMBEDDING_MODEL
)


def generate_embedding(text: str) -> list[float]:
    """
    Generate an embedding vector using Ollama.
    """

    if not text.strip():
        raise ValueError("Text cannot be empty.")

    url = f"{OLLAMA_BASE_URL}/api/embeddings"

    payload = {
        "model": EMBEDDING_MODEL,
        "prompt": text
    }

    try:
        response = requests.post(
            url,
            json=payload,
            timeout=120
        )

        response.raise_for_status()

        result = response.json()

        embedding = result.get("embedding")

        if not embedding:
            raise ValueError("Ollama returned an empty embedding.")

        return embedding

    except requests.RequestException as error:
        raise RuntimeError(
            f"Embedding generation failed: {error}"
        ) from error
