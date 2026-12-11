from alert import Alert

# [R5] Inheritance: Child class inherit attributes and abstract contract from Alert
class CheckAlert(Alert):
    """Creates health check alerts for animals."""

    def __init__(self):
        """Initialise a health check alert."""
        # [R5] Inheritance: Calls parent Alert.__init__() to reuse base initialization.
        super().__init__() #overiding

    def message(self, animal):
        name = getattr(animal, "name", str(animal))
        return f"Health check alert: {name} needs a check."
