class HealthScore:
    """Calculate a weighted project-health score as a percentage."""

    def __init__(self):
        self.total = 0
        self.max_score = 0
        self.details = []

    def add_check(self, name, status, points):
        """Record a check and its weight."""
        if points < 0:
            raise ValueError("Check points cannot be negative.")

        passed = bool(status)
        self.max_score += points
        earned_points = points if passed else 0
        self.total += earned_points

        self.details.append({
            "name": name,
            "status": passed,
            "points": earned_points,
            "possible_points": points,
        })

    def get_score(self):
        """Return the weighted score as a percentage from 0 to 100."""
        if self.max_score == 0:
            return 0
        return round((self.total / self.max_score) * 100)

    def get_details(self):
        return self.details
