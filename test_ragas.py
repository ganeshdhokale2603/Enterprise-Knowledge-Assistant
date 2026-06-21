from evaluation.ragas_eval import evaluate_response

question = "What is the leave policy?"

answer = """
Employees are entitled to 20 annual leave days.
"""

contexts = [
"""
Employees are entitled to 20 annual leave days.
Leave requests require manager approval.
"""
]

scores = evaluate_response(
    question,
    answer,
    contexts
)

print("\nRAGAS SCORES")
print(scores)