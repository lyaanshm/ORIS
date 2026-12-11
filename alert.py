
class Alert:
    """Creates general alerts for animals at the rehabilitation centre."""

    def __init__(self):
        """Initialise an alert."""
        pass

    def message(self, animal):
        name = getattr(animal, "name", str(animal))
        return f"Alert for {name}"
