from crew.crew_runner import run_enterprise_assistant

question = """
Who manages Project Phoenix and what is the escalation process for P1 incidents?
"""

result = run_enterprise_assistant(question)

print("\n")
print("=" * 80)
print("FINAL RESULT")
print("=" * 80)

print(result)