from crew.research_agent import ResearchAgent
from crew.response_agent import ResponseAgent

question = """
Who manages Project Phoenix and what is the escalation process for P1 incidents?
"""

research = ResearchAgent()

data = research.research(question)

response = ResponseAgent()

answer = response.generate(
    data["question"],
    data["contexts"],
    data["mcp_data"]
)

print(answer)