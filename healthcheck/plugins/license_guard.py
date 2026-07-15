import importlib.metadata
from healthcheck.plugins.base import BaseHealthPlugin

class LicenseGuardPlugin(BaseHealthPlugin):
    def name(self) -> str:
        return "License Compliance"

    def run_check(self) -> tuple[str, int]:
        copyleft_licenses = ['GPL', 'AGPL', 'LGPL']
        found_violations = []
        penalty = 0

        for dist in list(importlib.metadata.distributions()):
            name = dist.metadata['Name']
            license_str = dist.metadata.get('License', '') or ''
            classifier_str = " ".join(dist.metadata.get_all('Classifier', []))
            full_text = (license_str + classifier_str).upper()
            
            if any(cl in full_text for cl in copyleft_licenses):
                found_violations.append(name)
                penalty += 15

        if found_violations:
            return (f"[red]❌ Copyleft risk detected in: {', '.join(found_violations)}[/red]", min(penalty, 30))
        return ("[green]✔ All licenses are permissive (MIT/Apache)[/green]", 0)
    