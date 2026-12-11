
from alert import Alert


class FeedingAlert(Alert):
    """Creates feeding reminder alerts for animals."""

    def __init__(self):
        """Initialise a feeding alert."""
        super().__init__() #overide

    def message(self, animal):
        name = getattr(animal, "name", str(animal))
        return f"Feeding alert: {name} needs feeding."
