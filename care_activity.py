from abc import ABC, abstractmethod

class CareActivity(ABC):

    def __init__(self, animal_id: int, day: str, ranger_id: int) -> None:
        self.animal_id = animal_id
        self.day = day
        self.ranger_id = ranger_id

    @abstractmethod
    def label(self) -> str:
        """return a label describing the activity"""

    @abstractmethod
    def validate(self) -> bool:
        """validate the activity data"""


class FeedingTask(CareActivity):
    
    def __init__(
        self,
        animal_id: int,
        day: str,
        time: str,
        food: str,
        ranger_id: int,
    ) -> None:
        super().__init__(animal_id=animal_id, day=day, ranger_id=ranger_id)
        self.time = time
        self.food = food

    def label(self) -> str:
        return "Feeding"

    def validate(self) -> bool:
        return (
            isinstance(self.animal_id, int)
            and self.animal_id > 0
            and bool(self.day.strip())
            and bool(self.time.strip())
            and bool(self.food.strip())
            and isinstance(self.ranger_id, int)
            and self.ranger_id > 0
        )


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