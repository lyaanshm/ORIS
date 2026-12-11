from abc import ABC, abstractmethod

class Animal(ABC): #[R1] Classes & objects #[R4] Abstraction #[R10] Code organisation 


    """Abstract parent class representing animals at the rehabilitation centre.""" #[R10] Code organisation 
    
    total_animals = 0

    def __init__(self, id: int, name, species, age_group, status, zone, care_note=""):#[R2] Constructors & state 
        self.id = id
        self.name = name
        self.species = species
        self.age_group = age_group
        self.status = status
        self.zone = zone
        self.care_note = care_note

        Animal.total_animals += 1

    @property #[R3] Encapsulation 
    def display_name(self):
        return f"{self.name} ({self.species})"

    @abstractmethod#[R4] Abstraction 
    def eat(self):#[R6] Polymorphism 	
        pass

    @abstractmethod#[R4] Abstraction 
    def health_status(self):
        pass
