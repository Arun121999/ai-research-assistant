
from app.evaluation.evaluation_dataset import evaluation_dataset
from app.evaluation.evaluator import evaluate_question


results = []

print("\n========== RAG EVALUATION ==========\n")

for test_case in evaluation_dataset:

    result = evaluate_question(test_case, top_k=3)
    results.append(result)

    print("Question:", result["question"])
    print("Should Answer:", result["should_answer"])

    if result["should_answer"]:
        print("Expected Source:", result["expected_source"])
        print("Source Retrieval Hit:", result["source_retrieval_hit"])

    print("Retrieval Keyword Coverage:", result["retrieval_score"])
    print("Answer Keyword Coverage:", result["answer_score"])
    print("Retrieved Chunks:", result["retrieved_chunks"])

    if result["abstention_correct"] is not None:
        print("Abstention Correct:", result["abstention_correct"])

    print("Answer:", result["answer"])

    print("Sources:")

    for source in result["sources"]:
        print(f"- {source['source']} | Page {source['page']}")

    print("-----------------------------------")


# Separate answerable and unanswerable questions
answerable_results = [
    result for result in results
    if result["should_answer"]
]

unanswerable_results = [
    result for result in results
    if not result["should_answer"]
]


# Calculate average source retrieval hit
source_hits = [
    result["source_retrieval_hit"]
    for result in answerable_results
]

average_source_hit = (
    sum(source_hits) / len(source_hits)
    if source_hits else 0
)


# Calculate average retrieval keyword coverage
retrieval_scores = [
    result["retrieval_score"]
    for result in answerable_results
    if result["retrieval_score"] is not None
]

average_retrieval = (
    sum(retrieval_scores) / len(retrieval_scores)
    if retrieval_scores else 0
)


# Calculate average answer keyword coverage
answer_scores = [
    result["answer_score"]
    for result in answerable_results
    if result["answer_score"] is not None
]

average_answer = (
    sum(answer_scores) / len(answer_scores)
    if answer_scores else 0
)


# Calculate correct abstentions
abstention_passes = sum(
    result["abstention_correct"]
    for result in unanswerable_results
)


print("\n========== FINAL RESULTS ==========")

print("Total Questions:", len(results))
print("Answerable Questions:", len(answerable_results))
print("Unanswerable Questions:", len(unanswerable_results))

print("Average Source Retrieval Hit:", round(average_source_hit, 2))
print("Average Retrieval Keyword Coverage:", round(average_retrieval, 2))
print("Average Answer Keyword Coverage:", round(average_answer, 2))

print(
    "Correct Abstentions:",
    abstention_passes,
    "/",
    len(unanswerable_results)
)

print("\n===================================")
