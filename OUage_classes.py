from orangutan import Orangutan

class InfantOrangutan(Orangutan):
    def __init__(self, id, name, milk_schedule):
        super().__init__(id, name)
        self.milk_schedule = milk_schedule

    def eat(self):
        return f"{self.name} drinks milk ({self.milk_schedule})."

    def train(self):
        pass

class JuvenileOrangutan(Orangutan):
    def __init__(self, id, name, training_hours):
        super().__init__(id, name)
        self.training_hours = training_hours

    def eat(self):
        return f"{self.name} eats fruit and solid foods."

    def train(self):
        return f"{self.name} trains for {self.training_hours} hours a day."

class AdultOrangutan(Orangutan):
    def __init__(self, id, name, territory):
        super().__init__(id, name)
        self.territory = territory

    def eat(self):
        return f"{self.name} eats a variety of foods including fruits, leaves and insects."

    def train(self):
        return f"{self.name} patrols and defends its territory in {self.territory}."
