from abc import ABC, abstractmethod

# [R4] Abstraction: Animal(ABC) acts as base class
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

    # [R4] Abstraction: Enforces child classes to implement eat() for animal feeding behavior
    @abstractmethod
    # [R6] Polymorphism: Overrides abstract eat() with base orangutan feeding behavior
    def eat(self):
        pass

    # [R4] Abstraction: Enforces child classes to implement health_status() for health reporting
    @abstractmethod
    def health_status(self):
        pass
