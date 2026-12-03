
class Enclosure:
    def __init__(self, name, capacity):
        self.name = name
        self.animals = []
        self.capacity = capacity

    @property
    def capacity(self):
        return self._capacity

    @capacity.setter
    def capacity(self, value):
        if not isinstance(value, int) or isinstance(value, bool) or value <= 0:
            raise ValueError("Capacity must be a positive whole number.")

        if value < len(self.animals):
            raise ValueError("Capacity cannot be lower than the current number of animals.")

        self._capacity = value

    def add_animals(self, animal):
        if self.is_full():
            raise ValueError("The enclosure is already full.")

        if animal in self.animals:
            raise ValueError("This animal is already in the enclosure.")

        self.animals.append(animal)
        print(f"{animal.name} has been added to {self.name}.")

    def remove_animal(self, animal):

        if animal in self.animals:
            self.animals.remove(animal)
            print(f"{animal.name} has been removed from {self.name}.")
            return True

        print("Animal not found in this enclosure.")
        return False

    def is_full(self):
        return len(self.animals) >= self.capacity

    def __str__(self):
        return (
            f"Enclosure: {self.name}\n"
            f"Animals: {len(self.animals)}/{self.capacity}"
        )
