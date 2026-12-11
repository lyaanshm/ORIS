class Ranger:
    """Represents a ranger responsible for animal care."""
    total_rangers = 0

    def __init__(self, ranger_id, name, role):
        self.id = ranger_id
        self.name = name
        self.role = role

        Ranger.total_rangers += 1

    # [R3] Encapsulation: Controls how the system reads property getter self._name instead of exposing data.
    @property
    def name(self):
        return self._name

    # [R3] Encapsulation: Checks whether the value is non-empty string before user assign new name.
    @name.setter
    def name(self, value):
        if not isinstance(value, str) or not value.strip():
            raise ValueError("Name cannot be empty.")

        self._name = value

    # [R3] Encapsulation: Controls how the system reads property getter self._role instead of exposing data.
    @property
    def role(self):
        return self._role

    # [R3] Encapsulation: Checks whether the value is non-empty string before user assign new role.
    @role.setter
    def role(self, value):
        if not isinstance(value, str) or not value.strip():
            raise ValueError("Role cannot be empty.")

        self._role = value

    # [R7] Static Method: Helper method in Ranger to validate non-empty string names without needing instance or class state.
    @staticmethod
    def validate_name(name):
        return isinstance(name, str) and bool(name.strip())

    # [R7] Class Method: Operates on the Ranger class (cls) to return total_rangers.
    @classmethod
    def get_total_rangers(cls):
        return cls.total_rangers

    def feed_animal(self, animal):
        # Feed an animal and display the feeding result.
        print(f"{self.name} is feeding {animal.name}.")
        result = animal.eat()
        print(result)
        return result

    def view_lesson(self, lesson):
        """Display the details of a rehabilitation lesson."""
        print(f"\nLesson: {lesson.lesson_name}")
        print(f"Skill Type: {lesson.skill_type}")
        print(f"Skill Gained: {lesson.skill_gained}")

    def __str__(self):
        return f"{self.id} - {self.name} ({self.role})"
