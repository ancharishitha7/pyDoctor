from abc import ABC, abstractmethod

class BaseHealthPlugin(ABC):
    def __init__(self, project_path: str):
        """Initializes the plugin with the context of the scanned directory."""
        self.project_path = project_path

    @abstractmethod
    def name(self) -> str:
        """Returns the display title of the diagnostic test category."""
        pass

    @abstractmethod
    def run_check(self) -> tuple[str, int]:
        """Runs the validation test rule suite.
        
        Returns:
            tuple[str, int]: A tuple containing (status_message, score_deduction_penalty)
        """
        pass
    