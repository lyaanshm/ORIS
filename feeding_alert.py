from alert import Alert 


class FeedingAlert(Alert):#[R1] Classes & objects 
    """Creates feeding reminder alerts for animals.""" #[R10] Code organisation 


    def __init__(self): #[R2] Constructors & state 
        """Initialise a feeding alert."""
        super().__init__() #overide

    def message(self, animal):
        name = getattr(animal, "name", str(animal))
        return f"Feeding alert: {name} needs feeding."
