import importlib.metadata
import urllib.request
import json
from healthcheck.plugins.base import BaseHealthPlugin

class OutdatedCheckPlugin(BaseHealthPlugin):
    def name(self) -> str:
        return "Outdated Packages"

    def run_check(self) -> tuple[str, int]:
        outdated = []
        penalty = 0

        # Scan through packages installed in the local environment
        for dist in list(importlib.metadata.distributions()):
            name = dist.metadata['Name']
            current_version = dist.version
            
            # Skip python internal tooling packages
            if name in ['pip', 'setuptools', 'wheel', 'dependency-healthcheck']:
                continue

            try:
                # Query the official PyPI public API for package metadata
                url = f"https://pypi.org/pypi/{name}/json"
                with urllib.request.urlopen(url, timeout=3) as response:
                    data = json.loads(response.read().decode())
                    latest_version = data['info']['version']
                    
                    if current_version != latest_version:
                        outdated.append(f"{name} ({current_version} -> {latest_version})")
                        penalty += 2  # Small penalty per outdated package
            except Exception:
                # If offline or package isn't on PyPI, gracefully skip
                continue

        if outdated:
            summary = ", ".join(outdated[:3])  # Caps the display output length
            if len(outdated) > 3:
                summary += f" and {len(outdated) - 3} more"
            return (f"[yellow]⚠ Outdated: {summary}[/yellow]", min(penalty, 15))
        
        return ("[green]✔ All packages are up to date[/green]", 0)
    