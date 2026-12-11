
from animal import Animal 


class Orangutan(Animal):#[R1] Classes & objects  #[R5] Inheritance #[R10] Code organisation 

    """Represents an orangutan undergoing rehabilitation."""#[R10] Code organisation 
    RELEASE_SKILL = 5

    def __init__(self, id, name, stage="Unknown", status="Active",#[R2] Constructors & state 
                 zone="A", weight=0.0, care_note=""):

        # [R5] Inheritance: Reuses parent Animal.__init__() to set shared base attributes.
        super().__init__(
            id, name, "Orangutan", stage, status, zone, care_note
        )

        # [R3] Encapsulation: Protects orangutan's medical records data.
        self._weight = weight
        self._skill_level = 0
        self._stage = stage
        self._health_status = "Healthy"
        self._skill_list = []

    @property #[R3] Encapsulation 
    def weight(self):
        return self._weight

    @property #[R3] Encapsulation 
    def skill_level(self):
        return self._skill_level

    @skill_level.setter #[R3] Encapsulation 
    def skill_level(self, value):
        if not isinstance(value, int) or isinstance(value, bool) or value < 0:
            raise ValueError("Skill level must be a non-negative integer.")
        self._skill_level = value

    @property #[R3] Encapsulation 
    def stage(self):
        return self._stage

    @property #[R3] Encapsulation 
    def skill_list(self):
        return self._skill_list

    @property #[R3] Encapsulation 
    def enrichment(self):
        if self._skill_level < 3:
            return "Climbing ropes and puzzle feeders"
        return "Foraging challenges and nest building"

    def eat(self): #[R6] Polymorphism 	
        return f"{self.name} is eating."

    def health_status(self): #[R6] Polymorphism 	
        return self._health_status

    def train(self, skill="General training"):
        self._skill_list.append(skill)
        self.skill_level += 1
        return f"{self.name} learned: {skill}"

    def health_check(self, result="Healthy"):
        self._health_status = result
        self.status = result
        return f"{self.name}: {self._health_status}"

    def is_ready_for_release(self):
        return (
            self._skill_level >= Orangutan.RELEASE_SKILL
            and self._health_status == "Healthy"
        )

    def respond_to_event(self, event): #DNA B RANDOM EVENT: receives extra shelter
        if event == "Heavy rainfall":
            self.care_note = "Extra shelter provided due to heavy rainfall."
        elif event == "Food shortage":
            self.care_note = "Alternative food provided due to food shortage."

        return f"{self.name} (Orangutan): {self.care_note}"
