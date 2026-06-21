import sqlite3

conn = sqlite3.connect("mcp/company.db")

cursor = conn.cursor()

cursor.execute("""
SELECT project_name, manager, status
FROM projects
""")

for row in cursor.fetchall():
    print(row)

conn.close()