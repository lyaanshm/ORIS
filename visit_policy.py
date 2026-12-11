from centre_error import ValidateError, CapacityError


class VisitPolicy:
    """Manages visitor booking capacity rules."""

    CAPACITY = 20

    def __init__(self):
        """Initialise the visit policy."""
        pass

    # [R7] Class Method: Uses cls to access VisitPolicy.CAPACITY and validate booking capacity.
    @classmethod
    def check_capacity(cls, booked, places):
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
