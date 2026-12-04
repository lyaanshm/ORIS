class CentreError(Exception):
    """Base error for ORIS centre operations."""


class ValidateError(CentreError):
    """Raised when input validation fails."""


class CapacityError(CentreError):
    """Raised when requested places exceed centre capacity."""


class VisitPolicy:
    CAPACITY: int = 20

    @classmethod
    def check_capacity(cls, booked: int, places: int) -> bool:
        if (
            not isinstance(booked, int)
            or isinstance(booked, bool)
            or not isinstance(places, int)
            or isinstance(places, bool)
        ):
            raise ValidateError("Booked places and requested places must be integers.")

        if booked < 0 or places < 0:
            raise ValidateError("Booked places and requested places cannot be negative.")

        if booked + places > cls.CAPACITY:
            raise CapacityError(
                f"Exceeds maximum capacity of {cls.CAPACITY} visitors."
            )

        return True