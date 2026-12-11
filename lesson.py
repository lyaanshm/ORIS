class Lesson:  #[R1] Classes & objects 
    """Represents a rehabilitation lesson for orangutans.""" #[R10] Code organisation 

    def __init__(self, lesson_name, skill_type, skill_gained): #[R2] Constructors & state 

        self.lesson_name = lesson_name
        self.skill_type = skill_type
        self.skill_gained = skill_gained

    def teach(self, orangutan):
        print(f"{orangutan.name} is attending {self.lesson_name}.")
        print(f"Skill Type: {self.skill_type}")
        print(f"Skill Gained: {self.skill_gained}")

        if self.skill_gained not in orangutan.skill_list:
            orangutan.skill_list.append(self.skill_gained)
            orangutan.skill_level += 1
            print(f"{orangutan.name} has learned {self.skill_gained}.")
        else:
            print(f"{orangutan.name} already knows this skill.")

    def __str__(self):
        return (
            f"Lesson: {self.lesson_name}\n"
            f"Skill Type: {self.skill_type}\n"
            f"Skill Gained: {self.skill_gained}"
        )
