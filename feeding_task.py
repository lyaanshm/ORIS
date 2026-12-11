from care_activity import CareActivity

# [R5] Inheritance: Child class inherit attributes and abstract contract from CareActivity
class FeedingTask(CareActivity):
    """Represents a feeding activity assigned to an animal."""
    def __init__(self, animal_id, day, time, food, ranger_id):
        super().__init__(animal_id, day, ranger_id)
        self.time = time
        self.food = food

    # [R5] Inheritance: Implements abstract method label() from CareActivity for feeding tasks
    def label(self):
        return "Feeding"

    # [R5] Inheritance: Implements abstract method validate() from CareActivity plus feeding-specific checks
    def validate(self):
        if (
            not isinstance(self.animal_id, int)
            or isinstance(self.animal_id, bool)
            or self.animal_id <= 0
        ):
            return False

        if (
            not isinstance(self.ranger_id, int)
            or isinstance(self.ranger_id, bool)
            or self.ranger_id <= 0
        ):
            return False

        if not isinstance(self.day, str) or not self.day.strip():
            return False

        if not isinstance(self.time, str) or not self.time.strip():
            return False

        if not isinstance(self.food, str) or not self.food.strip():
            return False

        return True
