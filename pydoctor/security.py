from pathlib import Path
import re


class SecurityScanner:

    def __init__(self, project_path="."):
        self.project_path = Path(project_path)


    def check_gitignore(self):
        return (self.project_path / ".gitignore").exists()


    def scan_secrets(self):

        patterns = [
            r"password\s*=",
            r"api[_-]?key\s*=",
            r"secret\s*=",
            r"token\s*="
        ]

        findings = []


        ignored = {
            ".venv",
            "venv",
            ".git",
            "__pycache__"
        }


        for file in self.project_path.rglob("*.py"):

            if any(folder in file.parts for folder in ignored):
                continue


            try:
                with open(file, "r", encoding="utf-8") as f:

                    for line_number, line in enumerate(f, start=1):

                        for pattern in patterns:

                            if re.search(pattern, line, re.IGNORECASE):
                                findings.append(
                                    f"{file.name}:{line_number}"
                                )

            except Exception:
                pass


        return findings