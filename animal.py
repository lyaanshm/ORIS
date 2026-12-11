from abc import ABC, abstractmethod

class Animal(ABC):
    """Abstract parent class representing animals at the rehabilitation centre."""
    
    total_animals = 0

    def __init__(self, id: int, name, species, age_group, status, zone, care_note=""):
        self.id = id
        self.name = name
        self.species = species
        self.age_group = age_group
        self.status = status
        self.zone = zone
        self.care_note = care_note

        Animal.total_animals += 1

    @property
    def display_name(self):
        return f"{self.name} ({self.species})"

    @abstractmethod
    def eat(self):
        pass

    @abstractmethod
    def health_status(self):
        pass
