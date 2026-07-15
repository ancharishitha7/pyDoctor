import subprocess
import sys
from healthcheck.plugins.base import BaseHealthPlugin

class SecurityScanPlugin(BaseHealthPlugin):
    def name(self) -> str:
        return "Security Vulnerabilities"

    def run_check(self) -> tuple[str, int]:
        try:
            result = subprocess.run(
                [sys.executable, "-m", "pip_audit"],
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
                text=True
            )
            if result.returncode == 0:
                return ("[green]✔ No known vulnerabilities found[/green]", 0)
            else:
                return ("[red]❌ Vulnerabilities found! Run 'pip-audit' manually.[/red]", 20)
        except Exception:
            return ("[yellow]⚠ pip-audit scanner not active[/yellow]", 0)
        