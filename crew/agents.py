from dotenv import load_dotenv

load_dotenv()

from crewai import Agent, LLM
import os

anthropic_llm = LLM(
    model="anthropic/claude-sonnet-4-5-20250929",
    api_key=os.getenv("ANTHROPIC_API_KEY")
)

research_agent = Agent(
    role="Enterprise Research Specialist",
    goal="Retrieve enterprise information",
    backstory="Expert researcher",
    llm=anthropic_llm,
    verbose=True
)

response_agent = Agent(
    role="Response Generation Specialist",
    goal="Generate enterprise responses",
    backstory="Expert technical writer",
    llm=anthropic_llm,
    verbose=True
)

evaluation_agent = Agent(
    role="Evaluation Specialist",
    goal="Evaluate responses",
    backstory="Quality evaluator",
    llm=anthropic_llm,
    verbose=True
)