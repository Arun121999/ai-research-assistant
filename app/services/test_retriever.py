
from app.services.retriever import retrieve_relevant_chunks


question = "Why does a RAG application preserve page numbers?"

results = retrieve_relevant_chunks(question, top_k=3)

print("\nUser Question:", question)
print("\nRetrieved Results:")

for index, result in enumerate(results, start=1):
    print(f"\n--- Result {index} ---")
    print("Source:", result["metadata"].get("source"))
    print("Page:", result["metadata"].get("page"))
    print("Cosine Distance:", round(result["distance"], 4))
    print("Text:", result["text"])
