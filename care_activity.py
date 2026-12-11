from abc import ABC, abstractmethod


class CareActivity(ABC):
    """Abstract parent class for animal care activities."""

    def __init__(self, animal_id, day, ranger_id):
        self.animal_id = animal_id
        self.day = day
        self.ranger_id = ranger_id

    @abstractmethod
    def label(self):
        """Return a label describing the activity."""

    @abstractmethod
    def validate(self):
        """Validate the activity data."""
