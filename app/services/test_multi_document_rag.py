from app.services.rag_pipeline import generate_answer


questions = [
    "What is the purpose of embeddings?",
    "What is the difference between lists and tuples?"
]


for question in questions:

    print("\nQuestion:", question)

    result = generate_answer(question)

    print("\nAnswer:")
    print(result["answer"])

    print("\nSources:")

    for source in result["sources"]:
        print(
            f"- {source['source']} | Page {source['page']}"
        )

    print("\n" + "=" * 60)