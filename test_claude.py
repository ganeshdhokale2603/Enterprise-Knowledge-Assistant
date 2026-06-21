import os
from anthropic import Anthropic

client = Anthropic(
    api_key=os.getenv("OPENAI_API_KEY")
)

response = client.messages.create(
    model="claude-sonnet-4-5-20250929",
    max_tokens=100,
    messages=[
        {
            "role": "user",
            "content": "What is CrewAI?"
        }
    ]
)

print(response.content[0].text)