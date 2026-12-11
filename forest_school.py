import random
from centre_error import AccessDenied, ValidateError

random.seed(39) #DNA

class ForestSchool:
    """Manages animals, rangers, enclosures and activities at the centre."""
    def __init__(self):
        self.animals = []
        self.rangers = []
        self.enclosures = []
        self.lessons = []
        self.activity_count = 0

    def add_remove_animal(self, animal, action):
        if action == "add":
            if animal not in self.animals:
                self.animals.append(animal)
                print(f"{animal.name} has been added to Forest School.")
            else:
                print("Animal is already registered.")

        elif action == "remove":
            if animal in self.animals:
                self.animals.remove(animal)

                for enclosure in self.enclosures:
                    if animal in enclosure.animals:
                        enclosure.remove_animal(animal)
                print(f"{animal.name} has been removed from Forest School.")
            else:
                print("Animal not found.")
        else:
            print("Invalid action. Choose 'add' or 'remove'.")

    def schedule_lesson(self, lesson):
        if lesson not in self.lessons:
            self.lessons.append(lesson)
            print(f"{lesson.lesson_name} has been scheduled.")
        else:
            print("This lesson is already scheduled.")

    def assign_ranger(self, ranger):
        if ranger not in self.rangers:
            self.rangers.append(ranger)
            print(f"{ranger.name} has been assigned to Forest School.")
        else:
            print("Ranger is already assigned.")

    def trigger_random_event(self): #DNA
        events = ["Heavy rainfall", "Food shortage"]
        event = random.choice(events)

        print(f"\n!!! RANDOM EVENT: {event} !!!")

        for animal in self.animals:
            print(animal.respond_to_event(event))

    def feed_animal(self, ranger, animal):
        if ranger not in self.rangers:
            raise AccessDenied("Ranger is not registered.")

        if animal not in self.animals:
            raise ValidateError("Animal is not registered.")

        result = ranger.feed_animal(animal)

        self.activity_count += 1

        if self.activity_count % 3 == 0:
            self.trigger_random_event()

        return result

    def show_reports(self):
        print("\n===== FOREST SCHOOL REPORT =====")
        print("Total Animals:", len(self.animals))
        print("Total Rangers:", len(self.rangers))
        print("Total Enclosures:", len(self.enclosures))
        print("Total Lessons:", len(self.lessons))
