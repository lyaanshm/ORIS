from animal import Animal

# [R5] Inheritance: Child class inherit attributes and abstract contract from Animal
class OtherWildlife(Animal):
    """Represents other wildlife at the rehabilitation centre."""
    ENRICHMENT = {
        "Hornbill": "Fruit puzzle feeders and perches",
        "Sun Bear": "Log feeders and digging pits",
        "Proboscis Monkey": "Leafy browse feeders and high platforms",
        "Sea Turtle": "Floating feeders and varied pool depths",
    }
    HEALTH_RESULTS = ["Healthy", "Needs observation", "Sick"]

    def __init__(self, id, name, species, age_group, status, zone, care_note=""):
        # [R5] Inheritance: Reuses parent Animal.__init__() to initialise shared base attributes.
        super().__init__(id, name, species, age_group, status, zone, care_note)
        self._health_status = status

    @property
    def enrichment(self):
        return OtherWildlife.ENRICHMENT.get(self.species, "General enrichment toys")

    # [R5] Inheritance: Implements abstract method eat() required by the Animal base class.
    # [R6] Polymorphism: Overrides eat() with species-specific feeding output for other wildlife.
    def eat(self):
        return f"{self.name} the {self.species} is eating"

    # [R5] Inheritance: Implements abstract method health_status() required by the Animal base class.
    def health_status(self):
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
