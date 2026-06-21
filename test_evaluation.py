from rag.retriever import retrieve_context
from evaluation.ragas_eval import evaluate_response

question = "What is the leave policy?"

answer = """
Employees are entitled to 20 annual leaves per year.
Manager approval is required.
"""

contexts = [
    """
    Annual Leave Policy

    Employees are entitled to 20 annual leaves per year.

    Leave requests require manager approval.

    Unused leave can be carried forward up to 5 days.
    """
]

result = evaluate_response(
    question=question,
    answer=answer,
    contexts=contexts,
    ground_truth=""
)

print(result)