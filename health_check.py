from care_activity import CareActivity

class HealthCheck(CareActivity):

    def __init__(
        self,
        animal_id: int,
        day: str,
        observation: str,
        ranger_id: int,
    ) -> None:
        super().__init__(animal_id=animal_id, day=day, ranger_id=ranger_id)
        self.observation = observation

    def label(self) -> str:
        return "Health Check"

    def validate(self) -> bool:
        return (
            isinstance(self.animal_id, int)
            and self.animal_id > 0
            and bool(self.day.strip())
            and bool(self.observation.strip())
            and isinstance(self.ranger_id, int)
            and self.ranger_id > 0
        )