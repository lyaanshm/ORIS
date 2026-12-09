from animal import Animal


class Orangutan(Animal):
    RELEASE_SKILL = 5  

    def __init__(self, id, name, age_group="Unknown", status="Active",
                 zone="A", weight=0.0, care_note=""):
        super().__init__(id, name, "Orangutan", age_group, status, zone, care_note)

        
        self._weight = weight
        self._skill_level = 0
        self._stage = age_group
        self._health_status = "Healthy"   
        self._skill_list = []

   
    @property
    def weight(self):
        return self._weight

    @property
    def skill_level(self):
        return self._skill_level

    @property
    def stage(self):
        return self._stage

    @property
    def skill_list(self):
        return list(self._skill_list)

   
    @property
    def enrichment(self):
        if self._skill_level < 3:
            return "Climbing ropes and puzzle feeders"
        return "Foraging challenges and nest building"

   
    def eat(self):
        return f"{self.name} is eating."

    def health_status(self):
        return self._health_status

    
    def train(self, skill="General training"):
        self._skill_list.append(skill)
        self._skill_level += 1
        return f"{self.name} learned: {skill}"

    def health_check(self, result="Healthy"):
        self._health_status = result
        return f"{self.name}: {self._health_status}"

    def is_ready_for_release(self):
        return (self._skill_level >= Orangutan.RELEASE_SKILL
                and self._health_status == "Healthy")
