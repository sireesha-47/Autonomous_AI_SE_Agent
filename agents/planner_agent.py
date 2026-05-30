from langchain_ollama import ChatOllama


class PlannerAgent:

    def __init__(self):

        self.llm = ChatOllama(
            model="qwen2.5-coder:7b",
            temperature=0
        )

    def decide(self, prompt: str):

        lower_prompt = prompt.lower()

        repo_keywords = [
            "existing project",
            "repository",
            "repo",
            "codebase",
            "current project",
            "existing code"
        ]

        for keyword in repo_keywords:
            if keyword in lower_prompt:
                return "repo"

        return "coding"