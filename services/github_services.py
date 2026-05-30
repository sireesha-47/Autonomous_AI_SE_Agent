import os
from git import Repo


class GitHubService:

    def clone_repo(self, repo_url: str):

        repo_name = repo_url.split("/")[-1]

        save_path = f"repositories/{repo_name}"

        if os.path.exists(save_path):
            return save_path

        Repo.clone_from(repo_url, save_path)

        return save_path