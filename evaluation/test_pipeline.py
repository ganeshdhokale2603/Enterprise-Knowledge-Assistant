import sys
import os

sys.path.append(os.getcwd())

from rag.retriever import retrieve_context

question = "What is the leave policy?"

contexts = retrieve_context(question)

print("\nRetrieved Context:\n")

for idx, context in enumerate(contexts, start=1):
    print(f"Context {idx}")
    print(context)
    print("-" * 50)

answer = """
Employees are entitled to 20 annual leaves per year.
Leave requests require manager approval.
"""

print("\nGenerated Answer:\n")
print(answer)