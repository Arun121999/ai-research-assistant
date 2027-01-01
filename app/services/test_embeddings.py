
from app.services.document_loader import load_pdf
from app.services.chunking import create_chunks
from app.services.embeddings import generate_embedding

# Load PDF
documents = load_pdf("data/ai_research_assistant_sample.pdf")

# Create chunks
chunks = create_chunks(documents)

# Generate embedding for first chunk
text = chunks[0]["text"]

embedding = generate_embedding(
    "search_document: " + text
)

print("Embedding generated successfully!")
print("Embedding dimensions:", len(embedding))
print("First 10 values:", embedding[:10])
