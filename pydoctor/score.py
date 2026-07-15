class HealthScore:

    def __init__(self):
        self.total = 0
        self.max_score = 100
        self.details = []


    def add_check(self, name, status, points):

        if status:
            self.total += points

        self.details.append({
            "name": name,
            "status": status,
            "points": points if status else 0
        })


    def get_score(self):
        return self.total


    def get_details(self):
        return self.details
    