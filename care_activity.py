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