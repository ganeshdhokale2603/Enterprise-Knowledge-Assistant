from rag.retriever import retrieve_context
from evaluation.ragas_eval import evaluate_response

question = "What is the leave policy?"

# Retrieve context from ChromaDB
contexts = retrieve_context(question)

print("\n=== Retrieved Context ===\n")
for context in contexts:
    print(context)
    print("-" * 50)

# Simulated answer from LLM
answer = """
Employees are entitled to 20 annual leaves per year.
Leave requests require manager approval.
"""

print("\n=== Generated Answer ===\n")
print(answer)

# Run evaluation
result = evaluate_response(
    question=question,
    answer=answer,
    contexts=contexts
)

print("\n=== RAGAS Scores ===\n")
print(result)