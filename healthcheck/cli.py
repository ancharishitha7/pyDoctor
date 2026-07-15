import os
import sys
import click
import questionary
from rich.console import Console
from rich.table import Table
from rich.panel import Panel

# Import our engine from the neighbor file
from healthcheck.engine import HealthEngine

console = Console()

@click.command()
@click.argument('project_path', default='.', type=click.Path(exists=True, file_okay=False))
@click.option('--fix', is_flag=True, help="Trigger interactive fixes for any issues found.")
def main(project_path, fix):
    console.print(Panel.fit("[bold magenta]Python Dependency Health Checker[/bold magenta] 🚀\n[dim]Professional Edition[/dim]"))
    
    # Initialize the engine and run scans
    engine = HealthEngine(project_path)
    results, score, missing_env_keys = engine.run()

    # Build Diagnostics UI Table
    table = Table(title="Diagnostics Run", show_header=True, header_style="bold cyan")
    table.add_column("Category", style="bold white", width=30)
    table.add_column("Status", width=65)
    table.add_column("Impact", justify="right")

    for category, (status, penalty) in results.items():
        table.add_row(category, status, f"-{penalty}" if penalty > 0 else "0")

    console.print(table)
    console.print(f"\n[bold]Overall Score: {score}/100[/bold]\n")

    # Handle Interactive Auto-Fixes if --fix flag is set
    if fix:
        issues_fixed = False
        
        # Scenario: Missing Env Keys Fixer
        if missing_env_keys:
            console.print("[yellow]Found missing environment variables![/yellow]")
            if questionary.confirm("Would you like to populate missing keys in your local .env file?").ask():
                env_file = os.path.join(os.path.abspath(project_path), '.env')
                with open(env_file, 'a') as f:
                    for key in missing_env_keys:
                        val = questionary.password(f"Enter value for {key}:").ask()
                        if val:
                            f.write(f"\n{key}={val}")
                console.print("[green]✔ Environment keys successfully appended to .env![/green]")
                issues_fixed = True

        if issues_fixed:
            console.print("\n[bold green]🔄 Re-running diagnostics after fixes...[/bold green]")
            engine = HealthEngine(project_path)
            results, score, _ = engine.run()
            console.print(f"[bold green]Updated Score: {score}/100![/bold green]")
        else:
            console.print("[dim]No fixes were applied.[/dim]")

if __name__ == '__main__':
    main()
    