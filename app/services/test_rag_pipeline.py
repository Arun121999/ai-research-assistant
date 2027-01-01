
from app.services.rag_pipeline import generate_answer


test_questions = [
    "Why does a RAG application preserve page numbers?",
    "What is the capital of Japan?"
]

for question in test_questions:

    result = generate_answer(question)

    print("\n========== AI RESEARCH ASSISTANT ==========")

    print("\nQuestion:")
    print(question)

    print("\nGenerated Answer:")
    print(result["answer"])

    print("\nSources:")

    if result["sources"]:
        for source in result["sources"]:
            print(
                f"- Document: {source['source']} | "
                f"Page: {source['page']}"
            )
    else:
        print("No relevant sources found.")

    print("\n===========================================")
