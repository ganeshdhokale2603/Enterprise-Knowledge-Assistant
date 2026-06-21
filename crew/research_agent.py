from rag.retriever import retrieve_context
from mcp.sqlite_tool import get_project_manager


class ResearchAgent:

    def research(self, question):

        contexts = retrieve_context(question)

        project_data = None

        if "phoenix" in question.lower():
            project_data = get_project_manager("Phoenix")

        return {
            "question": question,
            "contexts": contexts,
            "mcp_data": project_data
        }