class Alert:

    def message(self, animal):
        name = getattr(animal, "name", str(animal))
        return f"Alert for {name}"