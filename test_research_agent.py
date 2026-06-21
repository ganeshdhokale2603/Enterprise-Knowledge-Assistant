from crew.research_agent import ResearchAgent

agent = ResearchAgent()

result = agent.research(
    "Who manages Project Phoenix and what is the escalation process for P1 incidents?"
)

print("\nQUESTION:")
print(result["question"])

print("\nMCP DATA:")
print(result["mcp_data"])

print("\nCONTEXTS:")
for i, c in enumerate(result["contexts"], start=1):
    print(f"\nContext {i}")
    print(c[:300])