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

    weighted_checks = [
        ("Virtual Environment", checks.check_virtual_environment(), 15),
        ("Dependencies", checks.check_requirements() or checks.check_pyproject(), 15),
        ("Git Repository", checks.check_git(), 15),
        ("Environment File", checks.check_env(), 10),
        ("Tests", checks.check_tests(), 15),
        ("Documentation", checks.check_readme(), 10),
    ]

    console.print("\n[bold cyan]📋 Project Checks[/bold cyan]")
    for name, passed, points in weighted_checks:
        score.add_check(name, passed, points)
        if passed:
            Report.success(name)
        else:
            Report.failure(name)

    quality = CodeQuality(project_path)
    console.print("\n[bold cyan]📊 Code Quality[/bold cyan]")
    console.print(f"Python Files: {quality.count_files()}")
    console.print(f"Lines of Code: {quality.count_lines()}")

    security = SecurityScanner(project_path)
    console.print("\n[bold cyan]🔐 Security Hygiene[/bold cyan]")
    if security.check_gitignore():
        Report.success(".gitignore Found")
    else:
        Report.failure(".gitignore Missing")

    recommendations = RecommendationEngine()
    suggestions = recommendations.analyze(checks, security, quality)

    console.print("\n[bold cyan]💡 Recommendations[/bold cyan]")
    if suggestions:
        for item in suggestions:
            console.print(f"→ {item}")
    else:
        Report.success("No recommendations from the configured checks.")

    Report.score(score.get_score())
