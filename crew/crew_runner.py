from crewai import Crew

from crew.agents import (
    research_agent,
    response_agent,
    evaluation_agent
)

from crew.tasks import create_tasks

from rag.retriever import retrieve_context
from mcp.sqlite_tool import get_project_manager


def run_enterprise_assistant(question):

    contexts = retrieve_context(question)

    context_text = "\n\n".join(contexts)

    mcp_data = get_project_manager("Phoenix")

    tasks = create_tasks(
        question,
        context_text,
        mcp_data,
        research_agent,
        response_agent,
        evaluation_agent
    )

    crew = Crew(
        agents=[
            research_agent,
            response_agent,
            evaluation_agent
        ],
        tasks=tasks,
        verbose=True
    )

    result = crew.kickoff()

    return result