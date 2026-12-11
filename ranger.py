class Ranger: #[R1] Classes & objects 
    """Represents a ranger responsible for animal care."""#[R10] Code organisation 
    total_rangers = 0

    def __init__(self, ranger_id, name, role):#[R2] Constructors & state 
        self.id = ranger_id
        self.name = name
        self.role = role

        Ranger.total_rangers += 1

    @property #[R3] Encapsulation 
    def name(self):
        return self._name

    @name.setter#[R3] Encapsulation 
    def name(self, value):
        if not isinstance(value, str) or not value.strip():
            raise ValueError("Name cannot be empty.")

        self._name = value

    @property#[R3] Encapsulation 
    def role(self):
        return self._role

    @role.setter#[R3] Encapsulation 
    def role(self, value):
        if not isinstance(value, str) or not value.strip():
            raise ValueError("Role cannot be empty.")

        self._role = value

    @staticmethod #[R7] Class & static methods 
    def validate_name(name):
        return isinstance(name, str) and bool(name.strip())

    @classmethod #[R7] Class & static methods 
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
