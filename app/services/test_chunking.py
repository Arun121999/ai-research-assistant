
from app.services.document_loader import load_pdf
from app.services.chunking import create_chunks
from app.services.chunking import validate_chunks


# Load PDF
documents = load_pdf("data/ai_research_assistant_sample.pdf")

# Create chunks
chunks = create_chunks(
    documents,
    chunk_size=500,
    overlap_sentences=1
)

validate_chunks(chunks, chunk_size=500)
print("All chunk validations passed!")

print("Chunking completed successfully!")
print("Total PDF pages:", len(documents))
print("Total chunks:", len(chunks))

for chunk in chunks:
    print("\nChunk:", chunk["metadata"]["chunk_index"])
    print("Source:", chunk["metadata"]["source"])
    print("Page:", chunk["metadata"]["page"])
    print("Text:", chunk["text"])
    print("Character count:", len(chunk["text"]))
    print("-" * 50)
