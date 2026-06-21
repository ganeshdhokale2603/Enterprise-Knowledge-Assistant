from crewai import Crew
from crew.agents import (
    create_research_agent,
    create_response_agent,
    create_reviewer_agent,
    create_evaluation_agent
)
from crew.tasks import (
    create_research_task,
    create_response_task,
    create_review_task,
    create_evaluation_task
)


def run_crew(question):

    research_agent = create_research_agent()

    response_agent = create_response_agent()

    reviewer_agent = create_reviewer_agent()

    evaluation_agent = create_evaluation_agent()

    research_task = create_research_task(
        research_agent,
        question
    )

    response_task = create_response_task(
        response_agent
    )

    review_task = create_review_task(
        reviewer_agent
    )

    evaluation_task = create_evaluation_task(
        evaluation_agent
    )

    crew = Crew(
        agents=[
            research_agent,
            response_agent,
            reviewer_agent,
            evaluation_agent
        ],
        tasks=[
            research_task,
            response_task,
            review_task,
            evaluation_task
        ],
        verbose=True
    )

    result = crew.kickoff()

    return result