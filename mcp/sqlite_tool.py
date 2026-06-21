import sqlite3

DB_PATH = "mcp/company.db"


def get_project_manager(project_name: str):

    conn = sqlite3.connect(DB_PATH)

    cursor = conn.cursor()

    cursor.execute(
        """
        SELECT manager, status
        FROM projects
        WHERE LOWER(project_name)=LOWER(?)
        """,
        (project_name,)
    )

    result = cursor.fetchone()

    conn.close()

    if result:
        return {
            "manager": result[0],
            "status": result[1]
        }

    return {
        "error": "Project not found"
    }


def get_employee_manager(employee_name: str):

    conn = sqlite3.connect(DB_PATH)

    cursor = conn.cursor()

    cursor.execute(
        """
        SELECT manager
        FROM employees
        WHERE LOWER(employee_name)=LOWER(?)
        """,
        (employee_name,)
    )

    result = cursor.fetchone()

    conn.close()

    if result:
        return result[0]

    return "Employee not found"


def get_ticket_status(ticket_number: str):

    conn = sqlite3.connect(DB_PATH)

    cursor = conn.cursor()

    cursor.execute(
        """
        SELECT status, priority
        FROM tickets
        WHERE ticket_number=?
        """,
        (ticket_number,)
    )

    result = cursor.fetchone()

    conn.close()

    if result:
        return {
            "status": result[0],
            "priority": result[1]
        }

    return {
        "error": "Ticket not found"
    }