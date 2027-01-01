
import hashlib
import chromadb

from app.core.config import CHROMA_PATH, COLLECTION_NAME


client = chromadb.PersistentClient(path=str(CHROMA_PATH))

collection = client.get_or_create_collection(
    name=COLLECTION_NAME,
    metadata={"hnsw:space": "cosine"}
)


def store_chunks(
    chunks: list[dict],
    embeddings: list[list[float]]
) -> None:

    if len(chunks) != len(embeddings):
        raise ValueError("Number of chunks and embeddings must match.")

    if not chunks:
        raise ValueError("No chunks provided.")

    ids = []
    documents = []
    metadatas = []
    sources = set()

    for chunk, embedding in zip(chunks, embeddings):

        text = chunk["text"]
        metadata = chunk["metadata"]

        source = metadata.get("source")
        chunk_index = metadata.get("chunk_index")

        if not source:
            raise ValueError("Chunk is missing source metadata.")

        if chunk_index is None:
            raise ValueError("Chunk is missing chunk_index metadata.")

        if not text.strip():
            raise ValueError("Empty chunk detected.")

        if not embedding:
            raise ValueError("Empty embedding detected.")

        document_id = hashlib.sha256(
            source.encode("utf-8")
        ).hexdigest()[:12]

        chunk_id = f"{document_id}_chunk_{chunk_index}"

        if chunk_id in ids:
            raise ValueError(f"Duplicate chunk ID: {chunk_id}")

        ids.append(chunk_id)
        documents.append(text)
        metadatas.append(metadata)
        sources.add(source)

    # Remove previous chunks belonging to these sources only.
    for source in sources:
        collection.delete(
            where={"source": source}
        )

    # Store the latest chunks and embeddings.
    collection.upsert(
        ids=ids,
        documents=documents,
        embeddings=embeddings,
        metadatas=metadatas
    )

    print(f"Successfully stored {len(chunks)} chunks!")


def get_collection():
    return collection
