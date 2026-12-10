from alert import Alert


class FeedingAlert(Alert):

    def message(self, animal):
        name = getattr(animal, "name", str(animal))
        return f"Feeding alert: {name} needs feeding."