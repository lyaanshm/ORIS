from abc import ABC, abstractmethod

# [R4] Abstraction: CareActivity(ABC) acts as base class
class CareActivity(ABC):
    """Abstract parent class for animal care activities."""

    def __init__(self, animal_id, day, ranger_id):
        self.animal_id = animal_id
        self.day = day
        self.ranger_id = ranger_id

    # [R4] Abstraction: Enforces child classes to implement label() to describe the activity
    @abstractmethod
    def label(self):
        """Return a label describing the activity."""

    # [R4] Abstraction: Enforces child classes to implement validate() for activity data checks
    @abstractmethod
    def validate(self):
        """Validate the activity data."""
