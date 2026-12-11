from abc import ABC, abstractmethod


class CareActivity(ABC):  #[R1] Classes & objects #[R4] Abstraction 
    """Abstract parent class for animal care activities.""" #[R10] Code organisation 

    def __init__(self, animal_id, day, ranger_id):#[R2] Constructors & state 

        self.animal_id = animal_id
        self.day = day
        self.ranger_id = ranger_id

    @abstractmethod#[R4] Abstraction 
    def label(self):
        """Return a label describing the activity."""

    @abstractmethod#[R4] Abstraction 
    def validate(self):
        """Validate the activity data."""
