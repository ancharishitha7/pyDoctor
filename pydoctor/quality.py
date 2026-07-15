from pathlib import Path


class CodeQuality:

    def __init__(self, project_path="."):
        self.project_path = Path(project_path)


    def get_python_files(self):

        ignored = {
            ".venv",
            "venv",
            "__pycache__",
            ".git",
            "node_modules"
        }

        python_files = []

        for file in self.project_path.rglob("*.py"):

            if any(folder in file.parts for folder in ignored):
                continue

            python_files.append(file)

        return python_files


    def count_files(self):
        return len(self.get_python_files())


    def count_lines(self):

        total_lines = 0

        for file in self.get_python_files():
            try:
                with open(file, "r", encoding="utf-8") as f:
                    total_lines += len(f.readlines())

            except Exception:
                pass

        return total_lines


    def largest_file(self):

        largest = None
        max_lines = 0

        for file in self.get_python_files():

            try:
                with open(file, "r", encoding="utf-8") as f:
                    lines = len(f.readlines())

                if lines > max_lines:
                    max_lines = lines
                    largest = file.name

            except Exception:
                pass

        return largest, max_lines


    def find_todos(self):

        todos = []

        for file in self.get_python_files():

            try:
                with open(file, "r", encoding="utf-8") as f:

                    for index, line in enumerate(f, start=1):

                        if "TODO" in line or "FIXME" in line:
                            todos.append(
                                f"{file.name}:{index}"
                            )

            except Exception:
                pass

        return todos
    