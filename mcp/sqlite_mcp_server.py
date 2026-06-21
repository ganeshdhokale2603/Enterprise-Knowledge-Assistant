from mcp.server.fastmcp import FastMCP
import sqlite3

mcp = FastMCP("CompanyDatabase")

DB_PATH = "mcp/company.db"


@mcp.tool()
def get_project(project_name: str):

    conn = sqlite3.connect(DB_PATH)

    cursor = conn.cursor()

    cursor.execute(
        """
        SELECT manager,status
        FROM projects
        WHERE LOWER(project_name)=LOWER(?)
        """,
        (project_name,)
    )

    row = cursor.fetchone()

    conn.close()

    if row:
        return {
            "manager": row[0],
            "status": row[1]
        }

    return {"error": "Project not found"}


if __name__ == "__main__":
    mcp.run()