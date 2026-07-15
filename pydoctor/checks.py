from pathlib import Path


class HealthChecks:

    def __init__(self, project_path="."):
        self.project_path = Path(project_path)


    def check_virtual_environment(self):
        return (self.project_path / ".venv").exists()


    def check_requirements(self):
        return (self.project_path / "requirements.txt").exists()


    def check_git(self):
        return (self.project_path / ".git").exists()


    def check_env(self):
        return (self.project_path / ".env").exists()


    # New Checks 🚀

    def check_tests(self):
        tests_folder = self.project_path / "tests"

        if tests_folder.exists():
            return True

        test_files = list(self.project_path.glob("test_*.py"))

        return len(test_files) > 0


    def check_readme(self):
        return (self.project_path / "README.md").exists()


    def count_python_files(self):
        python_files = list(self.project_path.rglob("*.py"))

        return len(python_files)


    def check_pyproject(self):
        return (self.project_path / "pyproject.toml").exists()


    def check_setup_file(self):
        return (self.project_path / "setup.py").exists()