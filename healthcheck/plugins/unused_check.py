import os
import re
import importlib.metadata
from healthcheck.plugins.base import BaseHealthPlugin

class UnusedCheckPlugin(BaseHealthPlugin):
    def name(self) -> str:
        return "Unused Dependencies"

    def run_check(self) -> tuple[str, int]:
        imported_modules = set()
        
        # Walk through the directory to find Python files
        for root, _, files in os.walk(self.project_path):
            # Skip virtual environments and hidden directories
            if '.venv' in root or '__pycache__' in root or '.git' in root:
                continue
                
            for file in files:
                if file.endswith('.py'):
                    with open(os.path.join(root, file), 'r', encoding='utf-8', errors='ignore') as f:
                        content = f.read()
                        # Regular expressions to look for typical python imports
                        imports = re.findall(r'^(?:import|from)\s+([a-zA-Z0-9_]+)', content, re.MULTILINE)
                        imported_modules.update(imports)

        unused = []
        # Compare imported modules against packages installed in the venv
        for dist in list(importlib.metadata.distributions()):
            pkg_name = dist.metadata['Name'].lower().replace('-', '_')
            
            # Filter out core tooling and the app itself
            if pkg_name in ['pip', 'setuptools', 'wheel', 'dependency_healthcheck', 'rich', 'click', 'questionary', 'pip_audit']:
                continue
                
            if pkg_name not in imported_modules:
                unused.append(dist.metadata['Name'])

        if unused:
            return (f"[yellow]⚠ Installed but unimported package(s): {', '.join(unused)}[/yellow]", 10)
        return ("[green]✔ Every installed package is utilized[/green]", 0)
    