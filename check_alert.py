from alert import Alert


class CheckAlert(Alert):
    """Creates health check alerts for animals."""

    def __init__(self):
        """Initialise a health check alert."""
        super().__init__() #overiding

    def message(self, animal):
        name = getattr(animal, "name", str(animal))
        return f"Health check alert: {name} needs a check."
