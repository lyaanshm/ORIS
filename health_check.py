from care_activity import CareActivity


class HealthCheck(CareActivity):  #[R1] Classes & objects #[R5] Inheritance 

    """Represents a health monitoring activity for an animal.""" #[R10] Code organisation 

    def __init__(self, animal_id, day, observation, ranger_id): #[R2] Constructors & state 
        super().__init__(animal_id, day, ranger_id)
        self.observation = observation

    # [R5] Inheritance: Implements abstract method label() from CareActivity for health check activities.
    def label(self):
        return "Health Check"

    # [R5] Inheritance: Implements abstract method validate() from CareActivity plus observation checks.
    def validate(self):
        if (
            not isinstance(self.animal_id, int)
            or isinstance(self.animal_id, bool)
            or self.animal_id <= 0
        ):
            return False

        if (
            not isinstance(self.ranger_id, int)
            or isinstance(self.ranger_id, bool)
            or self.ranger_id <= 0
        ):
            return False

        if not isinstance(self.day, str) or not self.day.strip():
            return False

        if (
            not isinstance(self.observation, str)
            or not self.observation.strip()
        ):
            return False

        return True
