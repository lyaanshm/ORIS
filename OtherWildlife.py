from animal import Animal

class OtherWildlife(Animal):#[R1] Classes & objects #[R5] Inheritance #[R10] Code organisation 

    """Represents other wildlife at the rehabilitation centre."""#[R10] Code organisation 
    ENRICHMENT = {
        "Hornbill": "Fruit puzzle feeders and perches",
        "Sun Bear": "Log feeders and digging pits",
        "Proboscis Monkey": "Leafy browse feeders and high platforms",
        "Sea Turtle": "Floating feeders and varied pool depths",
    }
    HEALTH_RESULTS = ["Healthy", "Needs observation", "Sick"]

    def __init__(self, id, name, species, age_group, status, zone, care_note=""): #[R2] Constructors & state 
        super().__init__(id, name, species, age_group, status, zone, care_note)
        self._health_status = status

    @property #[R3] Encapsulation
    def enrichment(self):
        return OtherWildlife.ENRICHMENT.get(self.species, "General enrichment toys")

    def eat(self): #[R6] Polymorphism 	
        return f"{self.name} the {self.species} is eating"

    def health_status(self):#[R6] Polymorphism 	
        return self._health_status

    def health_check(self, result):
        if result not in OtherWildlife.HEALTH_RESULTS:
            return f"Invalid result: {result}"
        self._health_status = result
        return f"{self.name}: {self._health_status}"

    def respond_to_event(self, event): #DNA B RANDOM EVENT: receives habitat protection
        if event == "Heavy rainfall":
            self.care_note = "Habitat protection provided due to heavy rainfall."
        elif event == "Food shortage":
            self.care_note = "Alternative feeding arrangements provided."

        return f"{self.name} ({self.species}): {self.care_note}"
