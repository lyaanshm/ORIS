from orangutan import Orangutan
from loggable_mixin import LoggableMixin #DNA A0,MIXIN

# [R5] Inheritance: Child class inheriting from Orangutan using super()
# [R10] Multi-file structure and class docstring
class InfantOrangutan(LoggableMixin, Orangutan):
    """Represents an infant orangutan undergoing rehabilitation."""
    def __init__(self, id, name, milk_schedule):
        super().__init__(id, name, stage="Infant") # [R5] Calls parent constructor
        self.milk_schedule = milk_schedule

    # [R6] Polymorphism: Overridden eat() method for infant stage
    def eat(self):
        return f"{self.name} drinks milk ({self.milk_schedule})."

    # [R6] Polymorphism: Overridden train() method for infant stage
    def train(self):
        return f"{self.name} is too young for formal training."


# [R5] Inheritance: Child class inheriting from Orangutan using super()
# [R10] Multi-file structure and class docstring
class JuvenileOrangutan(LoggableMixin, Orangutan):
    """Represents a juvenile orangutan undergoing rehabilitation."""
    def __init__(self, id, name, training_hours):
        super().__init__(id, name, stage="Juvenile") # [R5] Calls parent constructor
        self.training_hours = training_hours

    # [R6] Polymorphism: Overridden eat() method for juvenile stage
    def eat(self):
        return f"{self.name} eats fruit and solid foods."

    # [R6] Polymorphism: Overridden train() method for juvenile stage
    def train(self):
        self.skill_level += 1
        return (
            f"{self.name} trains for {self.training_hours} hours a day. "
            f"Skill level: {self.skill_level}."
        )


# [R5] Inheritance: Child class inheriting from Orangutan using super()
# [R10] Multi-file structure and class docstring
class AdultOrangutan(LoggableMixin, Orangutan):
    """Represents an adult orangutan undergoing rehabilitation."""
    def __init__(self, id, name, territory):
        super().__init__(id, name, stage="Adult") # [R5] Calls parent constructor
        self.territory = territory

    # [R6] Polymorphism: Overridden eat() method for adult stage
    def eat(self):
        return (
            f"{self.name} eats a variety of foods including "
            "fruits, leaves and insects."
        )

    # [R6] Polymorphism: Overridden train() method for adult stage
    def train(self):
        self.skill_level += 1
        return (
            f"{self.name} patrols and defends its territory "
            f"in {self.territory}. Skill level: {self.skill_level}."
        )
