from crewai.tools import BaseTool
from rag.retriever import retrieve_context
from mcp.sqlite_tool import get_project_manager


class RAGSearchTool(BaseTool):
    name: str = "Enterprise RAG Search"
    description: str = "Search company knowledge base"

    def _run(self, query: str):

        docs = retrieve_context(query)

        return "\n\n".join(docs)


class ProjectLookupTool(BaseTool):
    name: str = "Project Lookup Tool"
    description: str = "Get project manager information"

    def _run(self, project_name: str):

        result = get_project_manager(project_name)

        return str(result)