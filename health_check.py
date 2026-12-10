from care_activity import CareActivity

class HealthCheck(CareActivity):
    def __init__(self, animal_id, day, observation, ranger_id):
        super().__init__(animal_id, day, ranger_id)
        self.observation = observation

    def label(self):
        return "Health Check"

    def validate(self):
        if self.animal_id <= 0 or self.ranger_id <= 0:
            return False
        if not self.day or not self.observation:
            return False
        return True
