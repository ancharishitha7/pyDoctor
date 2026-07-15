from pathlib import Path

from rich.console import Console
from rich.panel import Panel
from rich.text import Text

console = Console()


class Report:


    @staticmethod
    def success(message):
        console.print(
            f"[bold green]✔ {message}[/bold green]"
        )


    @staticmethod
    def failure(message):
        console.print(
            f"[bold red]✘ {message}[/bold red]"
        )


    @staticmethod
    def title(message):
        console.print(
            f"\n[bold cyan]{message}[/bold cyan]"
        )


    @staticmethod
    def score(value):

        if value >= 90:
            status = "Excellent"
        elif value >= 70:
            status = "Good"
        elif value >= 50:
            status = "Needs Improvement"
        else:
            status = "Poor"


        content = Text()
        content.append(
            f"Health Score: {value}/100\n",
            style="bold yellow"
        )

        content.append(
            f"Status: {status}",
            style="bold"
        )


        console.print(
            Panel(
                content,
                title="🩺 PyDoctor Report"
            )
        )
    @staticmethod
    def generate_html(project_name, score, details):

        html = f"""
<!DOCTYPE html>
<html>

<head>

<title>PyDoctor Report</title>

<style>

body {{
    font-family: Arial;
    padding: 40px;
}}

.card {{
    border-radius: 10px;
    padding: 20px;
    margin: 20px 0;
    border: 1px solid #ddd;
}}

.good {{
    color: green;
}}

.bad {{
    color: red;
}}

</style>

</head>


<body>

<h1>🩺 PyDoctor Report</h1>

<div class="card">

<h2>Project: {project_name}</h2>

<h2 class="good">
Health Score: {score}/100
</h2>

</div>


<div class="card">

<h2>Checks</h2>

<ul>
"""

        for item in details:

            status = (
                "PASS"
                if item["status"]
                else "FAIL"
            )

            html += f"""
<li>
{item["name"]} :
{status}
</li>
"""


        html += """

</ul>

</div>


</body>

</html>
"""


        Path("pydoctor_report.html").write_text(
            html,
            encoding="utf-8"
        )


        console.print(
            "\n[bold green]✔ HTML Report Generated: pydoctor_report.html[/bold green]"
        )

    @staticmethod
    def info(message):
        console.print(
            f"[bold blue]ℹ {message}[/bold blue]"
        )