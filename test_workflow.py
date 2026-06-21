from crew.research_agent import ResearchAgent
from crew.response_agent import ResponseAgent
from crew.reviewer_agent import ReviewerAgent

question = "What is the leave policy?"

research_agent = ResearchAgent()
response_agent = ResponseAgent()
reviewer_agent = ReviewerAgent()

research_data = research_agent.research(question)

answer = response_agent.generate(
    research_data["question"],
    research_data["contexts"],
    research_data["mcp_data"]
)

review = reviewer_agent.review(answer)

print("\nQUESTION:")
print(question)

print("\nANSWER:")
print(answer)

print("\nREVIEW:")
print(review)