class CentreError(Exception):
    """Base exception for ORIS centre operations."""

    def __init__(self, message):
        super().__init__(message)


class ValidateError(CentreError):
    """Raised when input validation fails."""

    def __init__(self, message):
        super().__init__(message)


class AccessDenied(CentreError):
    """Raised when an action is not permitted."""

    def __init__(self, message):
        super().__init__(message)


class CapacityError(CentreError):
    """Raised when capacity limits are exceeded."""

    def __init__(self, message):
        super().__init__(message)