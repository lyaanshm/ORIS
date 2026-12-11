class Lesson:
    def __init__(self, lesson_name, skill_type, skill_gained):
        self.lesson_name = lesson_name
        self.skill_type = skill_type
        self.skill_gained = skill_gained

    def teach(self, orangutan):
        print(f"{orangutan.name} is attending {self.lesson_name}.")
        print(f"Skill Type: {self.skill_type}")
        print(f"Skill Gained: {self.skill_gained}")

    def __str__(self):
        return (
            f"Lesson: {self.lesson_name}\n"
            f"Skill Type: {self.skill_type}\n"
            f"Skill Gained: {self.skill_gained}"
        )
