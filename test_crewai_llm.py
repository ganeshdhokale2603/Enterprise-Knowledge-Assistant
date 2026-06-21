from crewai import Agent, Task, Crew, LLM
from dotenv import load_dotenv
import os

load_dotenv()

llm = LLM(
    model="anthropic/claude-sonnet-4-5-20250929",
    api_key=os.getenv("ANTHROPIC_API_KEY")
)

agent = Agent(
    role="Tester",
    goal="Answer questions",
    backstory="Helpful assistant",
    llm=llm,
    verbose=True
)

task = Task(
    description="Explain what CrewAI is.",
    expected_output="Short explanation",
    agent=agent
)

crew = Crew(
    agents=[agent],
    tasks=[task]
)

result = crew.kickoff()

print(result)