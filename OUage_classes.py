from orangutan import Orangutan
from loggable_mixin import LoggableMixin #DNA A0,MIXIN

class InfantOrangutan(LoggableMixin, Orangutan):
    """Represents an infant orangutan undergoing rehabilitation."""
    def __init__(self, id, name, milk_schedule):
        super().__init__(id, name, stage="Infant")
        self.milk_schedule = milk_schedule

    def eat(self):
        return f"{self.name} drinks milk ({self.milk_schedule})."

    def train(self):
        return f"{self.name} is too young for formal training."


class JuvenileOrangutan(LoggableMixin, Orangutan):
    """Represents a juvenile orangutan undergoing rehabilitation."""
    def __init__(self, id, name, training_hours):
        super().__init__(id, name, stage="Juvenile")
        self.training_hours = training_hours

    def eat(self):
        return f"{self.name} eats fruit and solid foods."

    def train(self):
        self.skill_level += 1
        return (
            f"{self.name} trains for {self.training_hours} hours a day. "
            f"Skill level: {self.skill_level}."
        )


class AdultOrangutan(LoggableMixin, Orangutan):
    """Represents an adult orangutan undergoing rehabilitation."""
    def __init__(self, id, name, territory):
        super().__init__(id, name, stage="Adult")
        self.territory = territory

    def eat(self):
        return (
            f"{self.name} eats a variety of foods including "
            "fruits, leaves and insects."
        )

    def train(self):
        self.skill_level += 1
        return (
            f"{self.name} patrols and defends its territory "
            f"in {self.territory}. Skill level: {self.skill_level}."
        )
