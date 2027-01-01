
from pathlib import Path

from app.services.document_loader import load_pdf
from app.services.chunking import create_chunks
from app.services.embeddings import generate_embedding
from app.services.vector_store import store_chunks, get_collection


DATA_DIR = Path("data")


def ingest_all_documents():

    pdf_files = sorted(DATA_DIR.glob("*.pdf"))

    if not pdf_files:
        raise FileNotFoundError("No PDF documents found in data folder.")

    all_chunks = []

    print("\n========== DOCUMENT INGESTION ==========\n")

    # 1. Load and chunk every PDF
    for pdf_path in pdf_files:

        print(f"Processing: {pdf_path.name}")

        documents = load_pdf(str(pdf_path))

        chunks = create_chunks(documents)

        all_chunks.extend(chunks)

        print(f"Pages extracted: {len(documents)}")
        print(f"Chunks created: {len(chunks)}")
        print("-----------------------------------")

    # 2. Generate embeddings for all chunks
    print("\nGenerating embeddings...")

    embeddings = [
        generate_embedding("search_document: " + chunk["text"])
        for chunk in all_chunks
    ]

    # 3. Store all documents together
    store_chunks(all_chunks, embeddings)

    # 4. Verify storage
    collection = get_collection()

    print("\n========== INGESTION SUMMARY ==========")

    print("PDF files processed:", len(pdf_files))
    print("Total chunks processed:", len(all_chunks))
    print("Total records in ChromaDB:", collection.count())

    for pdf_path in pdf_files:

        results = collection.get(
            where={"source": pdf_path.name},
            include=["metadatas"]
        )

        print(
            f"{pdf_path.name}: {len(results['ids'])} chunks stored"
        )

    print("\nIngestion completed successfully!")


if __name__ == "__main__":
    ingest_all_documents()
