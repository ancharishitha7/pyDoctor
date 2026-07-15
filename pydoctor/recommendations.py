from pathlib import Path


class RecommendationEngine:

    def __init__(self):
        self.recommendations = []


    def add(self, message):
        self.recommendations.append(message)


    def get(self):
        return self.recommendations



    def analyze(self, checks, security, quality):

        # Testing recommendation
        if not checks.check_tests():
            self.add(
                "Add pytest tests to improve project reliability."
            )


        # Documentation recommendation
        if not checks.check_readme():
            self.add(
                "Create README.md with setup and usage instructions."
            )


        # Environment recommendation
        if not checks.check_env():
            self.add(
                "Add .env.example instead of sharing secrets."
            )


        # Security recommendation
        if not security.check_gitignore():
            self.add(
                "Add .gitignore to protect unnecessary files."
            )


        # Code quality recommendation
        todos = quality.find_todos()

        if todos:
            self.add(
                "Resolve TODO/FIXME comments before production."
            )


        return self.recommendations