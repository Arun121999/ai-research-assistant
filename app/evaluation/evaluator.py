
from app.services.rag_pipeline import generate_answer
from app.services.retriever import retrieve_relevant_chunks


def evaluate_question(test_case: dict, top_k: int = 3) -> dict:

    question = test_case["question"]
    expected_keywords = test_case["expected_keywords"]
    expected_source = test_case["expected_source"]
    should_answer = test_case["should_answer"]

    # 1. Retrieve relevant chunks
    retrieved_chunks = retrieve_relevant_chunks(
        question,
        top_k=top_k
    )

    # 2. Check whether the expected document was retrieved
    retrieved_sources = [
        chunk["metadata"].get("source")
        for chunk in retrieved_chunks
    ]

    source_retrieval_hit = None

    if should_answer:
        source_retrieval_hit = (
            expected_source in retrieved_sources
        )

    # 3. Calculate retrieval keyword coverage
    retrieved_context = " ".join(
        chunk["text"].lower()
        for chunk in retrieved_chunks
    )

    retrieval_matches = [
        keyword for keyword in expected_keywords
        if keyword.lower() in retrieved_context
    ]

    retrieval_score = (
        len(retrieval_matches) / len(expected_keywords)
        if expected_keywords else None
    )

    # 4. Generate answer using retrieved chunks
    result = generate_answer(
        question,
        retrieved_chunks=retrieved_chunks
    )

    answer = result["answer"].lower()

    # 5. Calculate answer keyword coverage
    answer_matches = [
        keyword for keyword in expected_keywords
        if keyword.lower() in answer
    ]

    answer_score = (
        len(answer_matches) / len(expected_keywords)
        if expected_keywords else None
    )

    # 6. Check whether the assistant correctly abstained
    abstention_correct = None

    if not should_answer:
        abstention_phrases = [
            "no relevant information",
            "not contain enough information"
        ]

        abstention_correct = any(
            phrase in answer
            for phrase in abstention_phrases
        )

    return {
        "question": question,
        "should_answer": should_answer,
        "expected_source": expected_source,
        "source_retrieval_hit": source_retrieval_hit,
        "retrieval_score": retrieval_score,
        "answer_score": answer_score,
        "retrieved_chunks": len(retrieved_chunks),
        "abstention_correct": abstention_correct,
        "sources": result["sources"],
        "answer": result["answer"]
    }
