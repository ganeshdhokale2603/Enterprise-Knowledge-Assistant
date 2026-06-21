from crew.reviewer_agent import ReviewerAgent

reviewer = ReviewerAgent()

result = reviewer.review(
    "Employees are entitled to 20 annual leave days."
)

print(result)