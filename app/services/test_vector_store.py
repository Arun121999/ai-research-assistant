
from app.services.document_loader import load_pdf
from app.services.chunking import create_chunks
from app.services.embeddings import generate_embedding
from app.services.vector_store import store_chunks, get_collection

PDF_PATH = "data/ai_research_assistant_sample.pdf"


# 1. Load PDF
documents = load_pdf(PDF_PATH)

# 2. Create chunks
chunks = create_chunks(documents)

# 3. Generate embeddings
embeddings = [
    generate_embedding("search_document: " + chunk["text"])
    for chunk in chunks
]

# 4. Store chunks
store_chunks(chunks, embeddings)

# 5. Verify collection
collection = get_collection()

print("\nTotal records in ChromaDB:", collection.count())

print("\nStored document preview:")

results = collection.peek(limit=10)

for text, metadata, record_id in zip(
    results["documents"],
    results["metadatas"],
    results["ids"]
):
    print("\nID:", record_id)
    print("Text:", text)
    print("Metadata:", metadata)
