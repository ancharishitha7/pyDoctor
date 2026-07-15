from rich.console import Console

from pydoctor.scanner import ProjectScanner
from pydoctor.checks import HealthChecks
from pydoctor.score import HealthScore
from pydoctor.report import Report


console = Console()


def run_report(project_path="."):

    console.print(
        "\n[bold cyan]📄 PyDoctor Report Generator[/bold cyan]\n"
    )


    scanner = ProjectScanner(project_path)


    if not scanner.is_python_project():

        Report.failure(
            "Python project not detected."
        )

        return



    checks = HealthChecks(project_path)

    score = HealthScore()



    checks_data = [

        (
            "Virtual Environment",
            checks.check_virtual_environment(),
            15
        ),

        (
            "Dependencies",
            checks.check_requirements(),
            15
        ),

        (
            "Git Repository",
            checks.check_git(),
            15
        ),

        (
            "Environment File",
            checks.check_env(),
            10
        ),

        (
            "Tests",
            checks.check_tests(),
            15
        ),

        (
            "Documentation",
            checks.check_readme(),
            10
        ),

    ]



    for name, result, points in checks_data:

        score.add_check(
            name,
            result,
            points
        )



    final_score = score.get_score()



    Report.score(final_score)



    Report.generate_html(

        scanner.get_project_name(),

        final_score,

        score.get_details()

    )