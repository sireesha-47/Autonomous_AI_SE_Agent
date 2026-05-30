from langchain_ollama import ChatOllama


class ReviewerAgent:

    def __init__(self):

        self.llm = ChatOllama(
            model="qwen2.5-coder:7b",
            temperature=0.2
        )

    def review(self, code: str):

        prompt = f"""
Review the following code.

Improve:
- readability
- best practices
- structure
- error handling

Return improved final code.

Code:
{code}
"""

        response = self.llm.invoke(prompt)

        return response.content