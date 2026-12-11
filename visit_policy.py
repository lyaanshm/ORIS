from centre_error import ValidateError, CapacityError


class VisitPolicy: #[R1] Classes & objects 
    """Manages visitor booking capacity rules.""" #[R10] Code organisation 


    CAPACITY = 20

    def __init__(self):#[R2] Constructors & state 
        """Initialise the visit policy.""" #[R10] Code organisation 

        pass

    @classmethod#[R7] Class & static methods 

    def check_capacity(cls, booked, places):#[R8] Exception handling 
        if (
            not isinstance(booked, int)
            or isinstance(booked, bool)
            or not isinstance(places, int)
            or isinstance(places, bool)
        ):
            raise ValidateError(
                "Booked places and requested places must be integers."
            )

        if booked < 0 or places < 1:
            raise ValidateError(
                "Booked places cannot be negative and requested places must be positive."
            )

        if booked + places > cls.CAPACITY:
            raise CapacityError(
                f"Exceeds maximum capacity of {cls.CAPACITY} visitors."
            )

        return True
