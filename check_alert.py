from alert import Alert


class CheckAlert(Alert): #[R1] Classes & objects #[R5] Inheritance 

    """Creates health check alerts for animals.""" #[R10] Code organisation 


    def __init__(self):#[R2] Constructors & state 
        """Initialise a health check alert."""
        # [R5] Inheritance: Calls parent Alert.__init__() to reuse base initialization.
        super().__init__() #overiding

    def message(self, animal):
        name = getattr(animal, "name", str(animal))
        return f"Health check alert: {name} needs a check."
