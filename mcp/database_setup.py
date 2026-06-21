import sqlite3

conn = sqlite3.connect("mcp/company.db")

cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS projects (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    project_name TEXT,
    manager TEXT,
    status TEXT
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS employees (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    employee_name TEXT,
    department TEXT,
    manager TEXT
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS tickets (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    ticket_number TEXT,
    status TEXT,
    priority TEXT
)
""")

# Sample Data

cursor.execute("""
INSERT INTO projects(project_name, manager, status)
VALUES
('Phoenix', 'John Smith', 'Active'),
('Apollo', 'Jane Doe', 'Completed')
""")

cursor.execute("""
INSERT INTO employees(employee_name, department, manager)
VALUES
('Ganesh', 'Engineering', 'John Smith'),
('Rahul', 'QA', 'Jane Doe')
""")

cursor.execute("""
INSERT INTO tickets(ticket_number, status, priority)
VALUES
('INC001', 'Open', 'High'),
('INC002', 'Closed', 'Medium')
""")

conn.commit()
conn.close()

print("Database created successfully")