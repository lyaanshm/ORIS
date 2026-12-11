class Alert: #[R1] Classes & objects 
    """Creates general alerts for animals at the rehabilitation centre.""" #[R10] Code organisation 


    def __init__(self):#[R2] Constructors & state 

        """Initialise an alert."""
        pass

    def message(self, animal):
        name = getattr(animal, "name", str(animal))
        return f"Alert for {name}"
