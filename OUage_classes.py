from orangutan import Orangutan
from loggable_mixin import LoggableMixin #DNA A0,MIXIN

class InfantOrangutan(LoggableMixin, Orangutan):#[R1] Classes & objects  #[R5] Inheritance   #[R10] Code organisation 

    """Represents an infant orangutan undergoing rehabilitation.""" #[R10] Code organisation 
    def __init__(self, id, name, milk_schedule): #[R2] Constructors & state 
        super().__init__(id, name, stage="Infant")
        self.milk_schedule = milk_schedule

    def eat(self):#[R6] Polymorphism 	

        return f"{self.name} drinks milk ({self.milk_schedule})."

    def train(self):#[R6] Polymorphism 	

        return f"{self.name} is too young for formal training."


class JuvenileOrangutan(LoggableMixin, Orangutan):#[R1] Classes & objects #[R5] Inheritance   #[R10] Code organisation 

    """Represents a juvenile orangutan undergoing rehabilitation.""" #[R10] Code organisation
    def __init__(self, id, name, training_hours): #[R2] Constructors & state 
        super().__init__(id, name, stage="Juvenile")
        self.training_hours = training_hours

    def eat(self): #[R6] Polymorphism 	
        return f"{self.name} eats fruit and solid foods."

    def train(self): #[R6] Polymorphism 	
        self.skill_level += 1
        return (
            f"{self.name} trains for {self.training_hours} hours a day. "
            f"Skill level: {self.skill_level}."
        )


class AdultOrangutan(LoggableMixin, Orangutan):#[R1] Classes & objects #[R5] Inheritance   #[R10] Code organisation 

    """Represents an adult orangutan undergoing rehabilitation.""" #[R10] Code organisation 
    def __init__(self, id, name, territory): #[R2] Constructors & state 
        super().__init__(id, name, stage="Adult")
        self.territory = territory

    def eat(self):#[R6] Polymorphism 
        return (
            f"{self.name} eats a variety of foods including "
            "fruits, leaves and insects."
        )

    def train(self):#[R6] Polymorphism 
        self.skill_level += 1
        return (
            f"{self.name} patrols and defends its territory "
            f"in {self.territory}. Skill level: {self.skill_level}."
        )
