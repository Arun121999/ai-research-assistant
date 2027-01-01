
from app.services.retriever import retrieve_relevant_chunks
from app.services.rag_pipeline import generate_answer


question = (
    "What do embeddings represent in a RAG system, "
    "and how does Python handle exceptions using "
    "try and except blocks?"
)

print("\n========== CROSS-DOCUMENT RAG TEST ==========\n")

print("Question:", question)

# Retrieve information from the shared vector database
retrieved_chunks = retrieve_relevant_chunks(
    question,
    top_k=6
)

print("\nRetrieved Documents:")

for chunk in retrieved_chunks:
    print(
        f"- {chunk['metadata']['source']} "
        f"| Page {chunk['metadata']['page']}"
    )

# Generate an answer using retrieved context
result = generate_answer(
    question,
    retrieved_chunks=retrieved_chunks
)

print("\nGenerated Answer:")
print(result["answer"])

print("\nAnswer Sources:")

for source in result["sources"]:
    print(f"- {source['source']} | Page {source['page']}")

print("\n============================================")
