from rag.retriever import retrieve_context
from crew.response_agent import ResponseAgent

question = "What is the leave policy?"

contexts = retrieve_context(question)

agent = ResponseAgent()

answer = agent.generate(
    question=question,
    contexts=contexts
)

print("\nQUESTION:")
print(question)

print("\nANSWER:")
print(answer)