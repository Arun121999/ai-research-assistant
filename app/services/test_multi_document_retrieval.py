from app.services.retriever import retrieve_relevant_chunks


questions = [
    "What is the purpose of embeddings?",
    "What is the difference between lists and tuples?"
]


for question in questions:

    print("\nQuestion:", question)

    chunks = retrieve_relevant_chunks(
        question,
        top_k=3
    )

    for chunk in chunks:

        print("\nSource:", chunk["metadata"]["source"])
        print("Page:", chunk["metadata"]["page"])
        print("Distance:", round(chunk["distance"], 4))
        print("Text:", chunk["text"][:200])
        print("-" * 50)