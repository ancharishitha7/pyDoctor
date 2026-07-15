import sys

from rich.console import Console

from pydoctor.scanner import ProjectScanner
from pydoctor.checks import HealthChecks
from pydoctor.score import HealthScore
from pydoctor.quality import CodeQuality
from pydoctor.security import SecurityScanner
from pydoctor.recommendations import RecommendationEngine
from pydoctor.report import Report


console = Console()


def run_scan(project_path="."):

    console.print("\n[bold cyan]🩺 PyDoctor Scan[/bold cyan]\n")


    scanner = ProjectScanner(project_path)


    if not scanner.is_python_project():
        Report.failure("Python project not detected.")
        return


    Report.success("Python project detected.")


    checks = HealthChecks(project_path)

    score = HealthScore()


    if checks.check_virtual_environment():
        Report.success("Virtual Environment Found")
        score.add_check("Virtual Environment", True, 15)

    else:
        Report.failure("Virtual Environment Missing")
        score.add_check("Virtual Environment", False, 15)



    if checks.check_requirements():
        Report.success("requirements.txt Found")
        score.add_check("Dependencies", True, 15)

    else:
        Report.failure("requirements.txt Missing")
        score.add_check("Dependencies", False, 15)



    quality = CodeQuality(project_path)

    console.print("\n[bold cyan]📊 Code Quality[/bold cyan]")

    console.print(
        f"Python Files: {quality.count_files()}"
    )

    console.print(
        f"Lines of Code: {quality.count_lines()}"
    )


    security = SecurityScanner(project_path)

    console.print("\n[bold cyan]🔐 Security[/bold cyan]")

    if security.check_gitignore():
        Report.success(".gitignore Found")

    else:
        Report.failure(".gitignore Missing")



    recommendations = RecommendationEngine()

    suggestions = recommendations.analyze(
        checks,
        security,
        quality
    )


    console.print("\n[bold cyan]💡 Recommendations[/bold cyan]")


    for item in suggestions:
        console.print(f"→ {item}")



    final_score = score.get_score()

    Report.score(final_score)