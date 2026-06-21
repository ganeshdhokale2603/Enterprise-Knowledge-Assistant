from crewai import Task

def create_tasks(
    question,
    context,
    mcp_data,
    research_agent,
    response_agent,
    evaluation_agent
):

    research_task = Task(
        description=f"""
Question:
{question}

Retrieved Context:
{context}

MCP Data:
{mcp_data}

Analyze the information.
""",
        expected_output="Research summary",
        agent=research_agent
    )

    response_task = Task(
        description="""
Generate a complete answer using the research summary.
""",
        expected_output="Enterprise answer",
        agent=response_agent,
        context=[research_task]
    )

    evaluation_task = Task(
        description="""
Evaluate answer quality.

Check:
- Accuracy
- Relevance
- Completeness

Provide score out of 10.
""",
        expected_output="Evaluation report",
        agent=evaluation_agent,
        context=[response_task]
    )

    return [
        research_task,
        response_task,
        evaluation_task
    ]