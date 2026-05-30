from langchain_ollama import ChatOllama
from langchain_core.messages import (
    HumanMessage,
    SystemMessage
)

from services.github_services import GitHubService
from services.file_services import FileService

from prompts.repo_prompt import (
    REPO_ANALYSIS_PROMPT
)


class RepoAgent:

    def __init__(self):

        self.llm = ChatOllama(
            model="qwen2.5-coder:7b",
            temperature=0.2
        )

        self.github_service = GitHubService()

        self.file_service = FileService()

    def analyze_repository(self, repo_url: str):

        repo_path = (
            self.github_service.clone_repo(repo_url)
        )

        repo_content = (
            self.file_service.read_repository(repo_path)
        )

        messages = [
            SystemMessage(
                content=REPO_ANALYSIS_PROMPT
            ),
            HumanMessage(
                content=repo_content
            )
        ]

        response = self.llm.invoke(messages)

        return response.content