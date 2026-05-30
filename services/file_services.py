import os


class FileService:

    IGNORE_DIRS = {
        ".git",
        "__pycache__",
        "node_modules",
        "venv"
    }

    def read_repository(self, repo_path: str):

        repo_content = ""

        for root, dirs, files in os.walk(repo_path):

            dirs[:] = [
                d for d in dirs
                if d not in self.IGNORE_DIRS
            ]

            for file in files:

                if file.endswith((
                    ".py",
                    ".js",
                    ".ts",
                    ".md",
                    ".json"
                )):

                    file_path = os.path.join(root, file)

                    try:
                        with open(
                            file_path,
                            "r",
                            encoding="utf-8"
                        ) as f:

                            content = f.read()

                            repo_content += (
                                f"\n\nFILE: {file_path}\n"
                            )

                            repo_content += content[:3000]

                    except:
                        pass

        return repo_content