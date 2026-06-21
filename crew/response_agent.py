import os
from anthropic import Anthropic


class ResponseAgent:

    def __init__(self):

        self.client = Anthropic(
            api_key=os.getenv("ANTHROPIC_API_KEY")
        )

    def generate(
        self,
        question,
        contexts,
        mcp_data=None
    ):

        context_text = "\n".join(contexts)

        prompt = f"""
Question:
{question}

Enterprise Context:
{context_text}

Additional MCP Data:
{mcp_data}

Generate a professional answer.
"""

        response = self.client.messages.create(
            model="claude-sonnet-4-5-20250929",
            max_tokens=500,
            messages=[
                {
                    "role": "user",
                    "content": prompt
                }
            ]
        )

        return response.content[0].text