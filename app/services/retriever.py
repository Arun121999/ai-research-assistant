
from app.services.embeddings import generate_embedding
from app.services.vector_store import get_collection


def retrieve_relevant_chunks(
    question: str,
    top_k: int = 3,
    max_distance: float = 0.40
) -> list[dict]:

    if not question.strip():
        raise ValueError("Question cannot be empty.")

    if top_k <= 0:
        raise ValueError("top_k must be greater than zero.")

    if not 0 <= max_distance <= 2:
        raise ValueError("max_distance must be between 0 and 2.")

    collection = get_collection()

    total_records = collection.count()

    if total_records == 0:
        return []

    query_embedding = generate_embedding(
        "search_query: " + question
    )

    results = collection.query(
        query_embeddings=[query_embedding],
        n_results=min(top_k, total_records),
        include=["documents", "metadatas", "distances"]
    )

    retrieved_chunks = []

    for chunk_id, text, metadata, distance in zip(
        results["ids"][0],
        results["documents"][0],
        results["metadatas"][0],
        results["distances"][0]
    ):
        if distance <= max_distance:
            retrieved_chunks.append({
                "id": chunk_id,
                "text": text,
                "metadata": metadata,
                "distance": distance
            })

    return retrieved_chunks
