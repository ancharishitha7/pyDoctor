import os
import sys
import importlib.metadata
from healthcheck.plugins.base import BaseHealthPlugin

class HealthEngine:
    def __init__(self, project_path: str):
        self.project_path = os.path.abspath(project_path)
        self.score = 100
        self.results = {}
        self.plugins: list[BaseHealthPlugin] = []
        
        self.load_plugins()

    def load_plugins(self):
        """Discovers and instantiates registered plugins."""
        eps = importlib.metadata.entry_points()
        group = eps.select(group="healthcheck.plugins") if hasattr(eps, 'select') else eps.get("healthcheck.plugins", [])
        
        for entry_point in group:
            try:
                plugin_class = entry_point.load()
                self.plugins.append(plugin_class(self.project_path))
            except Exception as e:
                print(f"Failed to load plugin {entry_point.name}: {e}")

    def check_env_drift(self) -> tuple[str, int, list[str]]:
        """Scans for missing .env keys compared to .env.example."""
        example_path = os.path.join(self.project_path, '.env.example')
        env_path = os.path.join(self.project_path, '.env')

        if not os.path.exists(example_path):
            return ("[yellow]⚠ No .env.example found[/yellow]", 5, [])

        example_keys = set()
        with open(example_path, 'r', encoding='utf-8', errors='ignore') as f:
            for line in f:
                if line.strip() and not line.startswith('#') and '=' in line:
                    example_keys.add(line.split('=')[0].strip())

        actual_keys = set()
        if os.path.exists(env_path):
            with open(env_path, 'r', encoding='utf-8', errors='ignore') as f:
                for line in f:
                    if line.strip() and not line.startswith('#') and '=' in line:
                        actual_keys.add(line.split('=')[0].strip())

        missing = list(example_keys - actual_keys)
        if missing:
            return (f"[red]❌ Missing local .env keys: {', '.join(missing)}[/red]", 15, missing)
        return ("[green]✔ All .env keys configured[/green]", 0, [])

    def run(self):
        """Executes basic audits + loaded plugins."""
        # 1. Virtual Env Check
        is_venv = sys.prefix != sys.base_prefix or 'VIRTUAL_ENV' in os.environ
        if is_venv:
            self.results['Virtual Environment'] = ("[green]✔ Active[/green]", 0)
        else:
            self.results['Virtual Environment'] = ("[red]❌ Not Active[/red]", 15)
            self.score -= 15

        # 2. Env Drift Check
        env_msg, env_penalty, missing_keys = self.check_env_drift()
        self.results['Environment Configuration'] = (env_msg, env_penalty)
        self.score -= env_penalty

        # 3. Dynamic Plugin Checks
        for plugin in self.plugins:
            msg, penalty = plugin.run_check()
            self.results[plugin.name()] = (msg, penalty)
            self.score -= penalty

        return self.results, max(0, self.score), missing_keys
    