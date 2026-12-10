from alert import Alert


class CheckAlert(Alert):

    def message(self, animal):
        name = getattr(animal, "name", str(animal))
        return f"Health check alert: {name} needs a check."