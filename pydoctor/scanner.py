from pathlib import Path


class ProjectScanner:

    def __init__(self, project_path="."):
        self.project_path = Path(project_path)


    def is_python_project(self):

        indicators = [
            "requirements.txt",
            "pyproject.toml",
            "setup.py",
            ".venv",
        ]

        for item in indicators:
            if (self.project_path / item).exists():
                return True

        if list(self.project_path.glob("*.py")):
            return True

        return False


    def get_project_name(self):
        return self.project_path.name


    def get_python_files(self):
        return list(self.project_path.glob("*.py"))


    def get_path(self):
        return self.project_path